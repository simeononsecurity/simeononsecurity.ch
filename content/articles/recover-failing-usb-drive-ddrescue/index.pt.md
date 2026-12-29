---
title: "Como recuperar arquivos de uma unidade USB com falhas usando o GNU ddrescue"
date: 2026-12-29
lastmod: 2026-12-29
toc: true
draft: false
description: "Recupere arquivos de uma unidade USB com falhas no Linux. Retome a criação de uma imagem com o GNU ddrescue usando um arquivo de mapa e verifique os arquivos recuperados."
genre: ["Recuperação de dados", "Linux"]
tags: ["GNU ddrescue", "recuperação de arquivos de USB", "criação de imagens de disco", "PhotoRec"]
cover: "/img/cover/recover-failing-usb-drive-ddrescue.webp"
coverAlt: "Uma memória USB ao lado de uma unidade portátil, com um rastro de luz azul entre elas."
coverCaption: ""
---

A unidade USB apresenta erros de leitura enquanto o Linux ainda mostra a capacidade esperada? Se a unidade permanecer conectada, **crie uma imagem de toda a unidade com o GNU ddrescue**. Guarde a imagem de disco (uma cópia de todo o dispositivo) e o arquivo de mapa (um registro do progresso da cópia) em outra unidade física.

Retome a cópia com o arquivo de mapa e recupere os arquivos a partir da imagem. Se perder os arquivos for inaceitável, pare e procure um serviço profissional de recuperação.

O exercício usa uma imagem de 16 MiB com dois arquivos conhecidos. Você vai copiar o primeiro MiB, retomar a cópia com o mesmo arquivo de mapa e verificar os arquivos recuperados com as somas de verificação SHA-256 originais.

## Decida se deve parar

**Pare e procure um serviço profissional de recuperação** se não houver uma cópia de segurança e perder os arquivos for inaceitável. Faça o mesmo se o conector estiver danificado, a unidade aquecer mais do que o normal, o Linux indicar uma capacidade incorreta ou o dispositivo se desconectar repetidamente. Desconecte a unidade depois de interromper a criação da imagem. Evite reconexões e tentativas de reparo repetidas.

Tente uma primeira passagem de cópia se a unidade USB permanecer conectada, indicar a capacidade esperada e você aceitar o risco de perder dados. Mantenha a origem desmontada. Não formate a unidade com falhas, não repare o sistema de arquivos nem guarde nada nela. Consulte as [orientações de segurança do GNU ddrescue](https://www.gnu.org/software/ddrescue/manual/ddrescue_manual.html#Important-advice).

## Pratique com uma imagem descartável

Abra um terminal no Debian ou no Ubuntu com acesso de administrador para instalar as ferramentas do exercício. O pacote se chama `gddrescue` e o comando para criar a imagem é `ddrescue`.

```bash
sudo apt install gddrescue dosfstools mtools
```

### Crie a origem e registre as somas de verificação

Abra uma nova sessão de terminal para o exercício. Depois de criar o diretório temporário, execute todos os comandos do exercício com a sua conta de usuário normal e use arquivos comuns. O sistema de arquivos FAT começa no início da imagem. Por isso, o exercício dispensa uma tabela de partições e a montagem da imagem.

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

### Copie o primeiro MiB e retome a cópia

O primeiro comando limita a cópia a **1 MiB**. Assim, a cópia dos dados de teste íntegros para num ponto previsível. O exercício não introduz erros de leitura.

```bash
ddrescue --no-scrape --size=1MiB source.img rescue.img rescue.map
ddrescuelog --show-status rescue.map
wc -c < rescue.img
```

A imagem deve ter 1.048.576 bytes. O arquivo de mapa registra os intervalos copiados pelo ddrescue. Mantenha **os mesmos arquivos de entrada, saída e mapa** e remova o limite de tamanho. O ddrescue pula os intervalos já concluídos e copia o restante. Consulte o [manual do GNU ddrescue](https://www.gnu.org/software/ddrescue/manual/ddrescue_manual.html#Algorithm).

```bash
ddrescue --no-scrape source.img rescue.img rescue.map
ddrescuelog --show-status rescue.map
wc -c < rescue.img
cmp source.img rescue.img
```

Se as imagens coincidirem, o tamanho será de 16.777.216 bytes e `cmp` não produzirá nenhuma saída. Numa unidade real, alguns intervalos podem ficar ilegíveis. Para considerar a imagem completa, o total `rescued` do mapa deve coincidir com o tamanho da origem, e `non-tried`, `non-trimmed`, `non-scraped` e `bad-sector` devem estar todos a zero. O fim da execução, por si só, não dá essa garantia.

### Extraia e verifique os dois arquivos

Leia os arquivos de `rescue.img` e grave-os no diretório separado `recovered`. Confira ali as somas de verificação com a lista criada a partir dos arquivos originais.

```bash
mcopy -i rescue.img ::REPORT.TXT recovered/REPORT.TXT
mcopy -i rescue.img ::SAMPLE.BIN recovered/SAMPLE.BIN
(cd recovered && sha256sum -c ../SHA256SUMS)
```

Na saída em inglês, as duas linhas devem terminar em `OK`. Se uma soma não corresponder ou se faltar um arquivo, a verificação falhou. Numa recuperação real sem somas de verificação prévias, abra ou teste os arquivos recuperados num dispositivo de armazenamento em bom estado. Conseguir abrir um arquivo oferece menos garantias do que confirmar a coincidência das somas.

## Crie uma imagem da unidade com falhas no Linux

### Verifique a origem e o destino

Identifique **o dispositivo USB inteiro** pelo tipo de conexão, pelo modelo, pelo número de série, se disponível, e pelo tamanho. Para criar a imagem, use a entrada do disco, como `/dev/sdb`. Desmonte todas as partições montadas na origem pelo gerenciador de arquivos ou com `umount`. Confirme que a origem e as partições não exibem pontos de montagem.

```bash
lsblk -o NAME,SIZE,MODEL,SERIAL,TRAN,TYPE,MOUNTPOINTS
ls -l /dev/disk/by-id/
```

Use **outra unidade física** com espaço para toda a capacidade da unidade USB e para os arquivos recuperados. Escolha um sistema de arquivos que comporte uma imagem desse tamanho. Substitua `/mnt/healthy` pelo ponto de montagem real do destino. Localize na árvore de dispositivos de `lsblk` a origem indicada por `findmnt`.

Por exemplo, se `findmnt` mostrar `/dev/sdc1`, confira se `lsblk` lista essa partição em `/dev/sdc` e se a unidade USB com falhas é outro dispositivo, como `/dev/sdb`. Pare se o ponto de montagem não existir ou se não conseguir confirmar que o destino está em outra unidade física.

```bash
findmnt --mountpoint /mnt/healthy
df -h /mnt/healthy
```

Atribua a `source` o link verificado para o dispositivo inteiro em `/dev/disk/by-id/`, sem sufixo de partição. Defina `recovery` na unidade em bom estado. Crie um diretório novo para cada dispositivo USB. Se não conseguir criar o diretório ou tiver dúvidas sobre o link de origem, pare e confira os caminhos.

```bash
source=/dev/disk/by-id/REPLACE_WITH_VERIFIED_USB_ID
recovery=/mnt/healthy/usb-recovery
lsblk -o NAME,SIZE,MODEL,SERIAL,TRAN,TYPE,MOUNTPOINTS -- "$source"
mkdir -- "$recovery"
```

### Faça a primeira passagem

Confira a ordem dos argumentos antes de confirmar. A origem vem primeiro, depois o arquivo de imagem e, por fim, o arquivo de mapa. `--no-scrape` pula a fase de leitura minuciosa para que o ddrescue dedique menos esforço às áreas difíceis na primeira passagem.

```bash
sudo ddrescue --ask --no-scrape "$source" "$recovery/usb.img" "$recovery/usb.map"
ddrescuelog --show-status "$recovery/usb.map"
```

Se precisar parar, pressione **Ctrl+C** e deixe o ddrescue guardar o arquivo de mapa e encerrar. Antes de retomar, confirme novamente a identidade do dispositivo e o estado de montagem. Execute o mesmo comando com a mesma imagem e o mesmo arquivo de mapa. Mantenha os dois juntos durante e depois da recuperação. Consulte as [opções do GNU ddrescue](https://www.gnu.org/software/ddrescue/manual/ddrescue_manual.html#Invoking-ddrescue).

### Recupere os arquivos a partir da imagem

Se a ferramenta de recuperação conseguir ler o sistema de arquivos da imagem, tente copiar os arquivos com os nomes e as pastas intactos. Use uma ferramenta que abra a imagem em modo somente leitura. Trabalhe com uma cópia da imagem se for tentar reparar o sistema de arquivos.

Se não for possível ler o sistema de arquivos, experimente o **PhotoRec** na imagem. No Debian ou no Ubuntu, instale o pacote `testdisk` para obter o comando `photorec`. O PhotoRec procura assinaturas de arquivos e geralmente perde os nomes originais e a estrutura de diretórios.

```bash
mkdir -- "$recovery/photorec-output"
photorec "$recovery/usb.img"
```

Selecione a partição correspondente na imagem e escolha **Search** (Buscar). Escolha **Other** (Outro) para FAT, exFAT ou NTFS. Se o PhotoRec oferecer **Whole** (Partição inteira) para um sistema de arquivos danificado, escolha essa opção para examinar toda a partição selecionada.

Selecione `photorec-output` na unidade em bom estado. O PhotoRec grava os arquivos recuperados em pastas `recup_dir.*`. Consulte o [guia passo a passo do PhotoRec](https://www.cgsecurity.org/wiki/PhotoRec_Step_By_Step) para ver as telas de seleção.

### Decida se deve tentar reler as áreas ilegíveis

Confira os arquivos recuperados antes de voltar a ler a unidade USB. Se ainda faltarem arquivos essenciais e a unidade estiver estável, confirme a identidade da origem e o estado de montagem antes de tentar uma passagem adicional. Esse comando também permite a fase de leitura minuciosa. O número de novas tentativas não limita a duração.

```bash
sudo ddrescue --ask --retry-passes=1 "$source" "$recovery/usb.img" "$recovery/usb.map"
ddrescuelog --show-status "$recovery/usb.map"
```

Pare se a unidade começar a se desconectar, aquecer ou apresentar problemas de leitura mais graves. Se o ddrescue recuperar mais dados, repita a extração num novo diretório de saída para preservar os arquivos anteriores. Procure um serviço profissional de recuperação se os arquivos que faltam justificarem o esforço.

## Guarde os arquivos recuperados e verificados

Copie os arquivos recuperados que você verificou para outro local de armazenamento em bom estado. Mantenha a imagem e o arquivo de mapa juntos até conferir os arquivos de que precisava. Para outras plataformas e cenários, veja a [lista de ferramentas de recuperação de dados](/articles/best-data-recovery-tools-recover-lost-files/).
