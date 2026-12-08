---
title: "Mineração eficiente de Spacemesh com várias GPUs"
date: 2023-08-18
lastmod: 2026-12-08
toc: true
draft: false
description: "Aprenda a otimizar sua mineração de Spacemesh com várias GPUs usando o algoritmo PoST ecológico e a maximizar suas recompensas."
genre: ["Criptomoeda", "Cadeia de blocos", "Mineração", "Tecnologia", "Descentralizado", "Mineração com GPU", "Prova de espaço e tempo", "Ecológico", "Dicas de criptomoedas", "Ativos digitais"]
tags: ["Spacemesh", "Mineração", "GPUs", "Prova de espaço e tempo", "Criptomoeda", "Cadeia de blocos", "Ecológico", "Descentralizado", "Algoritmo PoST", "Guia de mineração", "Dicas de criptomoedas", "Recompensas", "Otimização", "Eficiente em energia", "Mineração com GPU", "Ativos digitais", "Tecnologia", "Descentralização", "Prova de espaço", "Mineração de espaço e tempo", "Maximizar a eficiência da mineração", "Criptomoeda ecológica", "Rede Spacemesh", "Configuração de mineração com GPU", "Mineração com várias GPUs", "Mineração descentralizada em cadeia de blocos", "Dicas de mineração de criptomoedas", "Mineração eficiente com GPU", "Algoritmo de prova de espaço e tempo", "Recompensas de criptomoedas"]
cover: "/img/cover/spacemesh-mining-gpus.webp"
coverAlt: "Uma ilustração em estilo de desenho animado mostrando várias GPUs trabalhando juntas para minerar Spacemesh."
coverCaption: "Minere com inteligência, minere mais verde!"
ref: ["/other/spacemesh-mining-eco-friendly-decentralized-rewards"]
---

## Introdução

O Spacemesh é uma plataforma de criptomoedas inovadora que usa um algoritmo de consenso eficiente em energia conhecido como "prova de espaço e tempo" (PoST) para a mineração, oferecendo uma alternativa ecológica às criptomoedas tradicionais de prova de trabalho (PoW) como o Bitcoin. Se você tem várias GPUs e interesse em minerar Spacemesh, este guia completo vai acompanhar você no processo de maximizar seu potencial de mineração com o poderoso aplicativo postcli.

{{< youtube id="_-OLJi3-038" >}}

## Fases da mineração de SpaceMesh e seus requisitos

### Primeira fase da mineração de SpaceMesh: plotagem do armazenamento

*A jornada da mineração de Spacemesh começa com a plotagem do armazenamento, um primeiro passo crítico.*

- *Requisitos:* uma **GPU de alto desempenho** é essencial para uma plotagem ideal, e a GTX 4090 é a opção mais rápida. **Observe** que normalmente são necessários cerca de **2 dias para plotar 1TB**. A plotagem com várias GPUs não é compatível nativamente, mas scripts inovadores da comunidade tornaram isso possível.

### Segunda fase da mineração de SpaceMesh: encontrar a prova no armazenamento existente

*A cada 14 dias, os smeshers têm a oportunidade de descobrir uma prova dentro do armazenamento existente, um processo que exige atenção minuciosa a aspectos específicos do hardware.*

- *Visão geral do processo:* o disco é lido, e a CPU precisa localizar a prova dentro do armazenamento para se qualificar à participação e às recompensas seguintes no período que vem. Fatores críticos incluem a **atribuição de CPU** e as **velocidades de leitura do disco**.

- *Hardware ideal:* usar um **núcleo Ryzen** recente permite lidar com esse processo com eficiência e alcançar uma prova mínima de **256GB** em uma hora. A janela completa permite 12 x 256GB por núcleo de CPU. É crucial garantir que o sistema tenha **velocidades de gravação** adequadas.

- *Expectativas de desempenho:* em um sistema Ryzen de 8 núcleos, espere conseguir enviar **12TB em 12 horas** para uma experiência de mineração fluida.


## Pré-requisitos

Antes de entrar no processo de mineração, verifique se você tem os seguintes pré-requisitos:

1. **Várias GPUs:** verifique se você tem pelo menos duas GPUs capazes de lidar com a mineração de Spacemesh de forma eficaz. O ideal é que todas as GPUs que você usar sejam iguais. O uso de um número ímpar de GPUs só é suportado ao executar os scripts abaixo manualmente.

| Nome                                                    | Descrição                                                             |
|---------------------------------------------------------|-------------------------------------------------------------------------|
| {{< centerbutton href="https://amzn.to/3NgmefN" >}}NVIDIA GeForce RTX 3060 Ti{{< /centerbutton >}} | GPU potente de faixa intermediária com excelente desempenho pelo preço.  6 dias por TB     |
| {{< centerbutton href="https://amzn.to/3R6FM7k" >}}NVIDIA GeForce RTX 3080 Ti{{< /centerbutton >}} | GPU de alto padrão com desempenho de primeira linha, ideal para entusiastas de jogos. 3,5 dias por TB |
| {{< centerbutton href="https://amzn.to/3GvHYR1" >}}NVIDIA GeForce RTX 3090{{< /centerbutton >}}    | GPU principal que oferece desempenho sem igual para jogos e tarefas.   3 dias por TB |
| {{< centerbutton href="https://amzn.to/3ReYzxe" >}}NVIDIA GeForce RTX 4060 Ti{{< /centerbutton >}} | GPU mais recente com desempenho cerca de 20% melhor que a RTX 3060 Ti, ótimo custo-benefício. 5 dias por TB |

2. **Armazenamento:** 

- [Unidades USB 3.0 SATA](https://amzn.to/41aZlzY) (100Mb/Sec)
- [Unidades SATA internas](https://amzn.to/3uNSAbj) (200Mb/Sec)
- [Unidades SSD](https://amzn.to/47NSVcu) (500Mb/Sec)
- [Unidades NVME SSD](https://amzn.to/3Nh5WTY) (3000-7000Mb/sec)

4. **Aplicativo postcli:** baixe o aplicativo postcli [aqui](https://github.com/spacemeshos/post/) e verifique se ele está instalado corretamente e disponível no caminho de ambiente do seu sistema.

## Minerar Spacemesh com várias GPUs

Para começar a minerar Spacemesh com várias GPUs, siga estes passos simples:

______

### Passo 1: configurar as variáveis

{{< youtube id="dHFNG7SyuqM" >}}

Abra um editor de texto ou um editor de scripts do PowerShell e defina as variáveis configuráveis conforme suas necessidades. 

O script fornecido já inclui algumas variáveis que você pode ajustar, mas o restante pode ser obtido do arquivo json ou key.bin que você recebe ao iniciar o smeshing no aplicativo spacemech GUI:

- **Valores especiais**:
  Esses valores podem ser obtidos do arquivo `postdata_metadata.json` na pasta quando você usou o go-spacemesh ou o aplicativo GUI.

  Esses valores podem ser obtidos do arquivo metadata.json na pasta quando você usou o go-spacemesh ou o aplicativo GUI. No entanto, precisamos alterar a codificação deles. 
  1. Obtenha os valores codificados em base64 do arquivo json e acesse este [decodificador base64](https://cryptii.com/pipes/text-to-base64).
  2. No codificador, você vai converter os IDs de nó e de compromisso do metadata.json, um de cada vez, usando text > base64 decode > bytes, hexadecimal, none. A saída dessa conversão é o valor de que você precisa.

  > **Nota**: *Agora convertemos esses valores para você na versão Windows do script. Se você tem a versão antiga, a versão Linux ou quer saber mais, assista ao vídeo acima.*

  - `$commitmentAtxId`: substitua pelo seu ID ATX de compromisso, um identificador exclusivo do seu compromisso de participar da rede Spacemesh. 
  *Deve ser convertido a partir do seu arquivo `postdata_metadata.json` com a instrução acima se você usar Linux, caso contrário copie diretamente do arquivo json.*

  - `$nodeId`: substitua pelo seu ID de nó.
  *Deve ser convertido a partir do seu arquivo `postdata_metadata.json` com a instrução acima se você usar Linux, ou usar os últimos 64 caracteres do seu arquivo `key.bin`, caso contrário copie diretamente do arquivo json.*

- **Valores padrão**
  Esses valores podem ser alterados manualmente para o que você quiser. Use o bom senso. Selecione o número de GPUs e copie e cole os valores se forem diferentes do arquivo `postdata_metadata.json`.

  - `$numGpus`: defina o número de GPUs que você quer usar para minerar. Por exemplo, `2` para duas GPUs.

  - `$LabelsPerUnit`: defina o número de rótulos por unidade de armazenamento. O valor padrão é `4294967296`.

  - `$MaxFileSize`: defina o tamanho máximo do arquivo. O valor padrão é `2147483648`.

  - `$numUnits`: defina o número de unidades de armazenamento a minerar. O valor padrão é `16`. Cada `num` equivale a **64 GigaBytes** de espaço de plotagem.

  - `$datadir`: defina o caminho do diretório de dados onde seus dados de mineração serão armazenados.

  - `$postcliPath`: defina o caminho exato do seu executável `postcli.exe`.

______

### Passo 2: executar o script

Salve o script com as variáveis definidas e execute-o no PowerShell. O script vai dividir automaticamente a carga de mineração entre as GPUs especificadas, otimizando a eficiência da mineração.

#### Windows

{{< youtube id="OdqIK7N0loE" >}}

```powershell
## Variáveis configuráveis
$numGpus = 2
$commitmentAtxId = ""
$nodeId = ""
$LabelsPerUnit = 4294967296
$MaxFileSize = 2147483648
$numUnits = 16
$datadir = "C:\root\post\data"
$postcliPath = "S:\postcli.exe" #Este deve ser o caminho completo do executável postcli.exe.

####################################
# Converta os dados copiados do postdata_metadata.json. NÃO MODIFIQUE
try{
    # Decodificar Base64 para bytes
    $commitmentAtxIdBytes = [System.Convert]::FromBase64String($commitmentAtxId)
    # Converter bytes para hexadecimal
    $commitmentAtxIdHex = -join ($commitmentAtxIdBytes | ForEach-Object { $_.ToString("X2") })
    # Pegar os primeiros 64 caracteres (32 bytes)
    $commitmentAtxId = $commitmentAtxIdHex.Substring(0, 64)
    # Exibir os resultados da conversão
    Write-Output "CommitmentAtxId após a conversão: $commitmentAtxId"
}
Catch{
    Write-Output "Não foi possível converter CommitmentAtxId, tentando passar como está..."
    $commitmentAtxId = $commitmentAtxId
}

try{
    # Converter NodeId de hexadecimal para bytes
    $nodeIdBytes = [System.Convert]::FromBase64String($nodeId)
    # Converter bytes para hexadecimal
    $nodeIdHex = -join ($nodeIdBytes | ForEach-Object { $_.ToString("X2") })
    # Pegar os primeiros 64 caracteres (32 bytes)
    $nodeId = $nodeIdHex.Substring(0, 64)
    # Exibir os resultados da conversão
    Write-Output "NodeId após a conversão: $nodeId"
    ####################################
}
Catch{
    Write-Output "Não foi possível converter nodeId, tentando passar como está..."
    $nodeId = $nodeId
}

$countBy = ($numUnits * 32) / $numGpus
$rangeCount = $numGpus
Write-Output "Se fizer manualmente, você pode usar os seguintes intervalos"

for ($i = 1; $i -le $rangeCount; $i++) `
{
    $rangeStart = ($i - 1) * $countBy
    $rangeEnd = $rangeStart + $countBy - 1

    Write-Output "Intervalo $i fromFile = $rangeStart, toFile = $rangeEnd"
}

foreach ($gpuIndex in 0..($numGpus - 1)) {
    # Calcular o intervalo de arquivos de cada GPU com o deslocamento concluído
    $fromFile = [int][math]::floor(($gpuIndex * ($numUnits * 32 / $numGpus)) + $completedOffset)
    $toFile = [int][math]::floor((($gpuIndex + 1) * ($numUnits * 32 / $numGpus)) - 1 + $completedOffset)

    Start-Process -FilePath "$postcliPath" -ArgumentList "-provider $gpuIndex", "-commitmentAtxId", $commitmentAtxId, "-id", $nodeId, "-labelsPerUnit", $LabelsPerUnit, "-maxFileSize", $MaxFileSize , "-numUnits", $numUnits, "-datadir", $datadir, "-fromFile", $fromFile, "-toFile", $toFile
}
```

##### Modificação manual do script de Spacemesh no Windows

Se você quer calcular os intervalos manualmente para solucionar problemas e ter mais visibilidade, pode comentar ou remover o laço foreach no script acima, e ele apenas imprimirá os intervalos para você executar o script anterior manualmente.

O que deve gerar algo como:

```txt
Se fizer manualmente, você pode usar os seguintes intervalos                                                         
Intervalo 1 fromFile = 0, toFile = 511                                                                        
Intervalo 2 fromFile = 512, toFile = 1023                                                                     
```   

Depois você pode pegar o comando start-process no laço foreach e recortá-lo do bloco for each, 
definir manualmente o número do `provider` e os valores de `fromFile` e `toFile` necessários e colá-los manualmente em terminais diferentes.
Isso também permite plotar uma plotagem em vários sistemas se você aproveitar o armazenamento em rede.

```bash
Start-Process -FilePath "$postcliPath" -ArgumentList "-provider 0", "-commitmentAtxId", $commitmentAtxId, "-id", $nodeId, "-labelsPerUnit", $LabelsPerUnit, "-maxFileSize", $MaxFileSize , "-numUnits", $numUnits, "-datadir", $datadir, "-fromFile", 0, "-toFile", 511
Start-Process -FilePath "$postcliPath" -ArgumentList "-provider 1", "-commitmentAtxId", $commitmentAtxId, "-id", $nodeId, "-labelsPerUnit", $LabelsPerUnit, "-maxFileSize", $MaxFileSize , "-numUnits", $numUnits, "-datadir", $datadir, "-fromFile", 512, "-toFile", 1023
```


#### Linux
```bash
#!/bin/bash

# Variáveis configuráveis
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

### Passo 2.5: avançado opcional - executar o script

#### Linux avançado

##### Script avançado para Linux

```bash
#!/bin/bash

# Variáveis configuráveis
desiredSizeGiB=1024 # 1TIB
datadir="/root/post/data"
commitmentAtxId=""
nodeId=""

## Valores automáticos
desiredSizeBytes=$(($desiredSizeGiB * 1024 * 1024 * 1024))
numGpus=$(nvidia-smi --query-gpu=name --format=csv,noheader | wc -l)
numGpus=$(($numGpus + 0)) # converter para inteiro
LabelsPerUnit=4294967296
MaxFileSize=2147483648
numUnits=$(($desiredSizeGiB / 64))           # 64 GiB por unidade
numUnits=$(($numUnits + 0))                  # converter para inteiro

# Script para executar o postcli em cada GPU
for ((gpuIndex=0; gpuIndex<numGpus; gpuIndex++)); do
    fromFile=$((gpuIndex * (numUnits * 32 / numGpus)))
    toFile=$(( (gpuIndex + 1) * (numUnits * 32 / numGpus) - 1 ))
    
    postcli -provider $gpuIndex -commitmentAtxId "$commitmentAtxId" -id "$nodeId" -labelsPerUnit $LabelsPerUnit -maxFileSize $MaxFileSize -numUnits $numUnits -datadir "$datadir" -fromFile $fromFile -toFile $toFile &
done
```
______

### Passo 3: monitorar o progresso da mineração

Com o script em execução, você pode monitorar o progresso da mineração. O aplicativo postcli vai começar a usar as GPUs especificadas para minerar Spacemesh com o algoritmo PoST. Cada GPU receberá um intervalo específico de unidades de armazenamento para garantir uma distribuição justa do trabalho.

______

## Calculadora de Spacemesh: otimizar seu potencial de mineração

{{< figure src="sos-spacemesh-calculator.webp" alt="Uma imagem do site spacemeshcalculator.com" link="https://www.spacemeshcalculator.com/" >}}


A [**calculadora de Spacemesh**](https://www.spacemeshcalculator.com/) é uma ferramenta indispensável para quem está começando na mineração de Spacemesh (SMH). Criada para simplificar a experiência de mineração, esta calculadora permite inserir o espaço em disco escolhido e receber estimativas detalhadas dos ganhos mensais e diários potenciais em SMH. Ao considerar dados cruciais como o Netspace atual, o ranking de Smesher e as Coinbases, a calculadora oferece uma visão do cenário competitivo da mineração de Spacemesh. Vale destacar que ela considera as especificações de hardware e oferece recomendações sobre a escolha de GPUs e os tempos de plotagem. Esta ferramenta dinâmica tem papel central na preparação dos futuros mineradores para o cenário em evolução das criptomoedas descentralizadas e oferece informações valiosas sobre os ganhos potenciais dentro da rede Spacemesh.

______

## Conclusão

Minerar Spacemesh com várias GPUs é uma forma eficiente de contribuir para a rede e, ao mesmo tempo, maximizar o potencial do seu hardware. Usando o script PowerShell fornecido junto com o aplicativo postcli, você pode minerar Spacemesh com o algoritmo PoST sem os cálculos intensivos em energia exigidos pelas criptomoedas baseadas em PoW.

Lembre-se sempre de manter o aplicativo postcli atualizado e de acompanhar quaisquer mudanças ou atualizações da rede Spacemesh. Boa mineração!

## Referências

1. [Site oficial do Spacemesh](https://spacemesh.io/)
2. [Repositório do Spacemesh no GitHub](https://github.com/spacemeshos/)
3. [Aplicativo Spacemesh POST CLI](https://github.com/spacemeshos/post)
4. [Comece com o Spacemesh](https://spacemesh.io/start/)
5. [Perguntas frequentes do Spacemesh](https://spacemesh.io/resources/)
6. [Publicação do SpaceMeshOS GPU](https://github.com/spacemeshos/gpu-post)
