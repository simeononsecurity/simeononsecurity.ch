---
title: "Mineria eficient de Spacemesh amb diverses GPU"
date: 2023-08-18
lastmod: 2026-12-08
toc: true
draft: false
description: "Apreneu a optimitzar la mineria de Spacemesh amb diverses GPU gràcies a l'algorisme PoST respectuós amb el medi ambient i a maximitzar les recompenses."
genre: ["Criptomoneda", "Cadena de blocs", "Mineria", "Tecnologia", "Descentralitzat", "Mineria amb GPU", "Prova d'espai i temps", "Respectuós amb el medi ambient", "Consells sobre criptomonedes", "Actius digitals"]
tags: ["Spacemesh", "Mineria", "GPU", "Prova d'espai i temps", "Criptomoneda", "Cadena de blocs", "Respectuós amb el medi ambient", "Descentralitzat", "Algorisme PoST", "Guia de mineria", "Consells sobre criptomonedes", "Recompenses", "Optimització", "Eficient energèticament", "Mineria amb GPU", "Actius digitals", "Tecnologia", "Descentralització", "Prova d'espai", "Mineria d'espai i temps", "Maximitzar l'eficiència de la mineria", "Criptomoneda respectuosa amb el medi ambient", "Xarxa Spacemesh", "Configuració de mineria amb GPU", "Mineria amb diverses GPU", "Mineria descentralitzada de cadena de blocs", "Consells de mineria de criptomonedes", "Mineria eficient amb GPU", "Algorisme de prova d'espai i temps", "Recompenses de criptomonedes"]
cover: "/img/cover/spacemesh-mining-gpus.webp"
coverAlt: "Una il·lustració d'estil de dibuix animat que mostra diverses GPU treballant juntes per minar Spacemesh."
coverCaption: "Mina amb intel·ligència, mina més verd!"
ref: ["/other/spacemesh-mining-eco-friendly-decentralized-rewards"]
---

## Introducció

Spacemesh és una plataforma de criptomonedes revolucionària que fa servir un algorisme de consens eficient energèticament conegut com a "prova d'espai i temps" (PoST) per a la mineria, i ofereix una alternativa respectuosa amb el medi ambient a les criptomonedes tradicionals de prova de treball (PoW) com Bitcoin. Si teniu diverses GPU i interès a minar Spacemesh, aquesta guia completa us acompanyarà pel procés de maximitzar el vostre potencial de mineria amb la potent aplicació postcli.

{{< youtube id="_-OLJi3-038" >}}

## Fases de la mineria de SpaceMesh i els seus requisits

### Primera fase de mineria de SpaceMesh: el traçat de l'emmagatzematge

*El viatge de la mineria de Spacemesh comença amb el traçat de l'emmagatzematge, un primer pas crític.*

- *Requisits:* una **GPU d'alt rendiment** és essencial per a un traçat òptim, i la GTX 4090 és l'opció més ràpida. **Fixeu-vos** que normalment calen uns **2 dies per traçar 1TB**. El traçat amb diverses GPU no és compatible de sèrie, però els scripts innovadors de la comunitat ho han fet possible.

### Segona fase de mineria de SpaceMesh: trobar la prova dins de l'emmagatzematge existent

*Cada 14 dies, els smeshers tenen l'oportunitat de descobrir una prova dins de l'emmagatzematge existent, un procés que requereix una atenció meticulosa a aspectes concrets del maquinari.*

- *Visió general del procés:* es llegeix el disc i la CPU ha de localitzar la prova dins de l'emmagatzematge per optar a la participació i a les recompenses posteriors del període següent. Els factors crítics inclouen l'**assignació de CPU** i les **velocitats de lectura del disc**.

- *Maquinari òptim:* utilitzar un **nucli Ryzen** recent permet gestionar aquest procés amb eficiència i assolir una prova mínima de **256GB** en una hora. La finestra completa permet 12 x 256GB per nucli de CPU. És crucial assegurar que el sistema tingui **velocitats d'escriptura** adequades.

- *Expectatives de rendiment:* en un sistema Ryzen de 8 nuclis, preveieu poder enviar **12TB en 12 hores** per a una experiència de mineria àgil.


## Requisits previs

Abans d'endinsar-vos en el procés de mineria, assegureu-vos de tenir els requisits previs següents:

1. **Diverses GPU:** assegureu-vos de tenir almenys dues GPU capaces de gestionar la mineria de Spacemesh amb eficàcia. L'ideal és que totes les GPU que feu servir siguin iguals. Només es compatible un nombre senar de GPU quan executeu els scripts següents manualment.

| Nom                                                    | Descripció                                                             |
|---------------------------------------------------------|-------------------------------------------------------------------------|
| {{< centerbutton href="https://amzn.to/3NgmefN" >}}NVIDIA GeForce RTX 3060 Ti{{< /centerbutton >}} | GPU potent de gamma mitjana amb un rendiment excel·lent pel seu preu.  6 dies per TB     |
| {{< centerbutton href="https://amzn.to/3R6FM7k" >}}NVIDIA GeForce RTX 3080 Ti{{< /centerbutton >}} | GPU d'alta gamma amb un rendiment de primer nivell, ideal per als aficionats als videojocs. 3,5 dies per TB |
| {{< centerbutton href="https://amzn.to/3GvHYR1" >}}NVIDIA GeForce RTX 3090{{< /centerbutton >}}    | GPU insígnia que ofereix un rendiment sense igual per a jocs i tasques.   3 dies per TB |
| {{< centerbutton href="https://amzn.to/3ReYzxe" >}}NVIDIA GeForce RTX 4060 Ti{{< /centerbutton >}} | La GPU més recent, amb un rendiment aproximadament un 20% millor que la RTX 3060 Ti i una gran relació qualitat-preu. 5 dies per TB |

2. **Emmagatzematge:** 

- [Unitats USB 3.0 SATA](https://amzn.to/41aZlzY) (100Mb/Sec)
- [Unitats SATA internes](https://amzn.to/3uNSAbj) (200Mb/Sec)
- [Unitats SSD](https://amzn.to/47NSVcu) (500Mb/Sec)
- [Unitats NVME SSD](https://amzn.to/3Nh5WTY) (3000-7000Mb/sec)

4. **Aplicació postcli:** baixeu l'aplicació postcli [aquí](https://github.com/spacemeshos/post/) i assegureu-vos que està instal·lada correctament i disponible al camí d'entorn del sistema.

## Minar Spacemesh amb diverses GPU

Per començar a minar Spacemesh amb diverses GPU, seguiu aquests passos senzills:

______

### Pas 1: configurar les variables

{{< youtube id="dHFNG7SyuqM" >}}

Obriu un editor de text o un editor d'scripts de PowerShell i definiu les variables configurables segons les vostres necessitats. 

L'script proporcionat ja inclou algunes variables que podeu ajustar, però la resta es poden obtenir del fitxer json o key.bin que rebeu quan comenceu a fer smeshing a l'aplicació spacemech GUI:

- **Valors especials**:
  Aquests valors es poden obtenir del fitxer `postdata_metadata.json` de la carpeta quan heu fet servir go-spacemesh o l'aplicació GUI.

  Aquests valors es poden obtenir del fitxer metadata.json de la carpeta quan heu fet servir go-spacemesh o l'aplicació GUI. Tanmateix, cal canviar-ne la codificació. 
  1. Obteniu els valors codificats en base64 del fitxer json i aneu a aquest [descodificador base64](https://cryptii.com/pipes/text-to-base64).
  2. A la codificadora, convertireu els identificadors de node i de compromís del metadata.json d'un en un amb text > base64 decode > bytes, hexadecimal, none. La sortida d'aquesta conversió és el valor que necessiteu.

  > **Nota**: *Ara els convertim per vosaltres a la versió de Windows de l'script. Si teniu la versió antiga, la versió de Linux o voleu saber-ne més, mireu el vídeo de dalt.*

  - `$commitmentAtxId`: substituïu-ho pel vostre identificador ATX de compromís, un identificador únic del vostre compromís de participar a la xarxa Spacemesh. 
  *S'ha de convertir des del vostre fitxer `postdata_metadata.json` amb la instrucció anterior si feu servir Linux, en cas contrari copieu-lo directament del fitxer json.*

  - `$nodeId`: substituïu-ho pel vostre identificador de node.
  *S'ha de convertir des del vostre fitxer `postdata_metadata.json` amb la instrucció anterior si feu servir Linux o amb els darrers 64 caràcters del vostre fitxer `key.bin`, en cas contrari copieu-lo directament del fitxer json.*

- **Valors estàndard**
  Aquests valors es poden canviar manualment al que vulgueu. Feu servir el sentit comú. Seleccioneu el nombre de GPU i copieu i enganxeu els valors si són diferents dels del fitxer `postdata_metadata.json`.

  - `$numGpus`: definiu el nombre de GPU que voleu utilitzar per minar. Per exemple, `2` per a dues GPU.

  - `$LabelsPerUnit`: definiu el nombre d'etiquetes per unitat d'emmagatzematge. El valor predeterminat és `4294967296`.

  - `$MaxFileSize`: definiu la mida màxima del fitxer. El valor predeterminat és `2147483648`.

  - `$numUnits`: definiu el nombre d'unitats d'emmagatzematge a minar. El valor predeterminat és `16`. Cada `num` equival a **64 GigaBytes** d'espai de traçat.

  - `$datadir`: definiu el camí del directori de dades on es desarà la informació de mineria.

  - `$postcliPath`: definiu el camí exacte del vostre executable `postcli.exe`.

______

### Pas 2: executar l'script

Deseu l'script amb les variables definides i executeu-lo a PowerShell. L'script dividirà automàticament la càrrega de mineria entre les GPU especificades i optimitzarà l'eficiència de la mineria.

#### Windows

{{< youtube id="OdqIK7N0loE" >}}

```powershell
## Variables configurables
$numGpus = 2
$commitmentAtxId = ""
$nodeId = ""
$LabelsPerUnit = 4294967296
$MaxFileSize = 2147483648
$numUnits = 16
$datadir = "C:\root\post\data"
$postcliPath = "S:\postcli.exe" #Ha de ser el camí complet de l'executable postcli.exe.

####################################
# Convertiu les dades copiades de postdata_metadata.json. NO MODIFIQUEU
try{
    # Descodificar Base64 a bytes
    $commitmentAtxIdBytes = [System.Convert]::FromBase64String($commitmentAtxId)
    # Convertir bytes a hexadecimal
    $commitmentAtxIdHex = -join ($commitmentAtxIdBytes | ForEach-Object { $_.ToString("X2") })
    # Agafar els primers 64 caràcters (32 bytes)
    $commitmentAtxId = $commitmentAtxIdHex.Substring(0, 64)
    # Mostrar els resultats de la conversió
    Write-Output "CommitmentAtxId després de la conversió: $commitmentAtxId"
}
Catch{
    Write-Output "No s'ha pogut convertir CommitmentAtxId, es prova de passar tal com és..."
    $commitmentAtxId = $commitmentAtxId
}

try{
    # Convertir NodeId d'hexadecimal a bytes
    $nodeIdBytes = [System.Convert]::FromBase64String($nodeId)
    # Convertir bytes a hexadecimal
    $nodeIdHex = -join ($nodeIdBytes | ForEach-Object { $_.ToString("X2") })
    # Agafar els primers 64 caràcters (32 bytes)
    $nodeId = $nodeIdHex.Substring(0, 64)
    # Mostrar els resultats de la conversió
    Write-Output "NodeId després de la conversió: $nodeId"
    ####################################
}
Catch{
    Write-Output "No s'ha pogut convertir nodeId, es prova de passar tal com és..."
    $nodeId = $nodeId
}

$countBy = ($numUnits * 32) / $numGpus
$rangeCount = $numGpus
Write-Output "Si ho feu manualment, podeu fer els intervals següents"

for ($i = 1; $i -le $rangeCount; $i++) `
{
    $rangeStart = ($i - 1) * $countBy
    $rangeEnd = $rangeStart + $countBy - 1

    Write-Output "Interval $i fromFile = $rangeStart, toFile = $rangeEnd"
}

foreach ($gpuIndex in 0..($numGpus - 1)) {
    # Calcular l'interval de fitxers de cada GPU amb el desplaçament completat
    $fromFile = [int][math]::floor(($gpuIndex * ($numUnits * 32 / $numGpus)) + $completedOffset)
    $toFile = [int][math]::floor((($gpuIndex + 1) * ($numUnits * 32 / $numGpus)) - 1 + $completedOffset)

    Start-Process -FilePath "$postcliPath" -ArgumentList "-provider $gpuIndex", "-commitmentAtxId", $commitmentAtxId, "-id", $nodeId, "-labelsPerUnit", $LabelsPerUnit, "-maxFileSize", $MaxFileSize , "-numUnits", $numUnits, "-datadir", $datadir, "-fromFile", $fromFile, "-toFile", $toFile
}
```

##### Modificació manual de l'script de Spacemesh a Windows

Si voleu calcular els intervals manualment per diagnosticar problemes i tenir més visibilitat, podeu comentar o eliminar el bucle foreach de l'script de dalt i només imprimirà els intervals perquè executeu l'script anterior manualment.

Que us hauria de donar una cosa com això:

```txt
Si ho feu manualment, podeu fer els intervals següents                                                         
Interval 1 fromFile = 0, toFile = 511                                                                        
Interval 2 fromFile = 512, toFile = 1023                                                                     
```   

Aleshores podeu agafar l'ordre start-process del bucle foreach i retallar-la del bloc for each, 
definir manualment el número `provider` i els valors `fromFile` i `toFile` necessaris i enganxar-los manualment en terminals diferents.
Això també us permet traçar un traçat en diversos sistemes si aprofiteu l'emmagatzematge en xarxa.

```bash
Start-Process -FilePath "$postcliPath" -ArgumentList "-provider 0", "-commitmentAtxId", $commitmentAtxId, "-id", $nodeId, "-labelsPerUnit", $LabelsPerUnit, "-maxFileSize", $MaxFileSize , "-numUnits", $numUnits, "-datadir", $datadir, "-fromFile", 0, "-toFile", 511
Start-Process -FilePath "$postcliPath" -ArgumentList "-provider 1", "-commitmentAtxId", $commitmentAtxId, "-id", $nodeId, "-labelsPerUnit", $LabelsPerUnit, "-maxFileSize", $MaxFileSize , "-numUnits", $numUnits, "-datadir", $datadir, "-fromFile", 512, "-toFile", 1023
```


#### Linux
```bash
#!/bin/bash

# Variables configurables
numGpus=2
commitmentAtxId=""
nodeId=""
LabelsPerUnit=4294967296
MaxFileSize=2147483648
numUnits=16
datadir="\root\post\data"

# Script
for ((gpuIndex=0; gpuIndex<numGpus; gpuIndex++)); do
    fromFile=$((gpuIndex * (numUnits * 32 / numGpus)))
    toFile=$(( (gpuIndex + 1) * (numUnits * 32 / numGpus) - 1 ))
    
    postcli -provider $gpuIndex -commitmentAtxId "$commitmentAtxId" -id "$nodeId" -labelsPerUnit $LabelsPerUnit -maxFileSize $MaxFileSize -numUnits $numUnits -datadir "$datadir" -fromFile $fromFile -toFile $toFile &
done
```

### Pas 2.5: avançat opcional - executar l'script

#### Linux avançat

##### Script avançat de Linux

```bash
#!/bin/bash

# Variables configurables
desiredSizeGiB=1024 # 1 TiB
datadir="/root/post/data"
commitmentAtxId=""
nodeId=""

## Valors automàtics
desiredSizeBytes=$(($desiredSizeGiB * 1024 * 1024 * 1024))
numGpus=$(nvidia-smi --query-gpu=name --format=csv,noheader | wc -l)
numGpus=$(($numGpus + 0)) # convertir a enter
LabelsPerUnit=4294967296
MaxFileSize=2147483648
numUnits=$(($desiredSizeGiB / 64))           # 64 GiB per unitat
numUnits=$(($numUnits + 0))                  # convertir a enter

# Script per executar postcli a cada GPU
for ((gpuIndex=0; gpuIndex<numGpus; gpuIndex++)); do
    fromFile=$((gpuIndex * (numUnits * 32 / numGpus)))
    toFile=$(( (gpuIndex + 1) * (numUnits * 32 / numGpus) - 1 ))
    
    postcli -provider $gpuIndex -commitmentAtxId "$commitmentAtxId" -id "$nodeId" -labelsPerUnit $LabelsPerUnit -maxFileSize $MaxFileSize -numUnits $numUnits -datadir "$datadir" -fromFile $fromFile -toFile $toFile &
done
```
______

### Pas 3: supervisar el progrés de la mineria

Un cop l'script s'executi, podeu supervisar el progrés de la mineria. L'aplicació postcli començarà a utilitzar les GPU especificades per minar Spacemesh amb l'algorisme PoST. Cada GPU rebrà un interval concret d'unitats d'emmagatzematge per garantir una distribució justa de la feina.

______

## Calculadora de Spacemesh: optimitzar el vostre potencial de mineria

{{< figure src="sos-spacemesh-calculator.webp" alt="Una imatge del lloc web spacemeshcalculator.com" link="https://www.spacemeshcalculator.com/" >}}


La [**calculadora de Spacemesh**](https://www.spacemeshcalculator.com/) és una eina indispensable per a qui s'inicia en la mineria de Spacemesh (SMH). Dissenyada per simplificar l'experiència de mineria, aquesta calculadora permet introduir l'espai de disc triat i rebre estimacions detallades dels guanys mensuals i diaris potencials en SMH. Tenint en compte dades crucials com el Netspace actual, la classificació de Smesher i les Coinbases, la calculadora ofereix una visió del panorama competitiu de la mineria de Spacemesh. Cal destacar que té en compte les especificacions del maquinari i ofereix recomanacions sobre l'elecció de GPU i els temps de traçat. Aquesta eina dinàmica té un paper central a l'hora de preparar els futurs miners per al panorama canviant de les criptomonedes descentralitzades i ofereix informació valuosa sobre els guanys potencials dins de la xarxa Spacemesh.

______

## Conclusió

Minar Spacemesh amb diverses GPU és una manera eficient de contribuir a la xarxa i, alhora, maximitzar el potencial del vostre maquinari. Si feu servir l'script de PowerShell proporcionat juntament amb l'aplicació postcli, podeu minar Spacemesh amb l'algorisme PoST sense els càlculs intensius en energia que requereixen les criptomonedes basades en PoW.

Recordeu sempre de mantenir l'aplicació postcli actualitzada i d'informar-vos de qualsevol canvi o actualització de la xarxa Spacemesh. Bona mineria!

## Referències

1. [Lloc web oficial de Spacemesh](https://spacemesh.io/)
2. [Repositori de Spacemesh a GitHub](https://github.com/spacemeshos/)
3. [Aplicació Spacemesh POST CLI](https://github.com/spacemeshos/post)
4. [Comença amb Spacemesh](https://spacemesh.io/start/)
5. [Preguntes freqüents de Spacemesh](https://spacemesh.io/resources/)
6. [Publicació de SpaceMeshOS GPU](https://github.com/spacemeshos/gpu-post)
