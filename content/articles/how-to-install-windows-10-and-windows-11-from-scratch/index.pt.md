---
title: "Como Baixar um ISO Limpo do Windows e Instalar do Zero"
date: 2023-02-20
toc: true
draft: false
description: Aprenda como baixar um arquivo ISO limpo do Windows e instalar o Windows do zero com este guia passo a passo.
tags:
- Windows 10
- Windows 11
- Arquivo ISO
- Instalação limpa
- Ferramenta de Criação de Mídia
- USB inicializável
- Mídia de instalação
- BIOS
- Firmware UEFI
- Instalação personalizada
- Chave do produto
- Sistema 64 bits
- Sistema 32 bits
- Rufus
- ImgBurn
- CDBurnerXP
- HashCalc
- Utilitário de Verificação MD5 & SHA
- Tipo de sistema
cover: /img/cover/A_cartoon_image_of_a_person_holding_a_USB_stick.webp
coverAlt: Uma imagem em desenho animado de uma pessoa segurando um pendrive com o logo do Windows e um sinal de verificação, em frente a uma tela de computador com o logo do Windows.
coverCaption: ''
lastmod: 2027-01-01
---

**Como Baixar um ISO Limpo do Windows 10 ou 11 e Instalar o Windows do Zero**

Se você planeja instalar o Windows em um computador novo ou deseja fazer uma instalação limpa para eliminar quaisquer problemas que esteja enfrentando, baixar um arquivo ISO limpo do Windows é um passo inicial essencial. Neste artigo, cobriremos os passos para baixar um ISO limpo do Windows 10 ou 11 e guiaremos você pelo processo de instalação.

## Parte 1: Baixando um Arquivo ISO Limpo do Windows

### Passo 1: Verifique o Tipo do Seu Sistema

O primeiro passo para baixar um ISO limpo do Windows é verificar o tipo do seu sistema. Você precisa saber se possui um sistema 32 bits ou 64 bits, pois isso determinará qual arquivo ISO baixar.

Para verificar o tipo do seu sistema no Windows 10, siga estes passos:

1. Abra o menu Iniciar e clique em "Configurações."
2. Clique em "Sistema."
3. Clique em "Sobre."
4. Em "Especificações do dispositivo", verifique a entrada "Tipo de sistema".

Se você tem um sistema 32 bits, precisará baixar a versão 32 bits do Windows. Se tiver um sistema 64 bits, pode baixar a versão 32 bits ou 64 bits, mas recomendamos a versão 64 bits para melhor desempenho.

### Passo 2: Baixe a Ferramenta de Criação de Mídia

Para baixar um ISO limpo do Windows, usaremos a Ferramenta de Criação de Mídia da Microsoft. Você pode baixá-la diretamente do site da Microsoft seguindo estes passos:

1. Vá para a [página de download do Windows 10 da Microsoft](https://www.microsoft.com/en-us/software-download/windows10).
2. Role até a seção "Criar mídia de instalação do Windows 10" e clique em "Baixar ferramenta agora."
3. Salve o arquivo no seu computador.

Se você deseja baixar o Windows 11, o processo é semelhante. Você pode baixar a Ferramenta de Criação de Mídia na [página de download do Windows 11 da Microsoft](https://www.microsoft.com/en-us/software-download/windows11) e seguir os mesmos passos.

### Passo 3: Execute a Ferramenta de Criação de Mídia

Depois de baixar a Ferramenta de Criação de Mídia, execute-a no seu computador. Você será perguntado se deseja atualizar seu PC atual ou criar mídia de instalação. Escolha a opção "Criar mídia de instalação" e clique em "Avançar."

### Passo 4: Escolha Seu Idioma, Edição e Arquitetura

O próximo passo é escolher seu idioma, edição e arquitetura. Você pode deixar o idioma definido para o seu idioma atual ou escolher outro idioma, se preferir.

Para a edição, escolha a versão do Windows que deseja instalar. Você terá a opção entre Windows 10 Home e Windows 10 Pro, ou Windows 11 Home e Windows 11 Pro.

Para a arquitetura, selecione o tipo de sistema que você determinou no Passo 1. Se você tem um sistema 64 bits, recomendamos selecionar a versão 64 bits para melhor desempenho.

### Passo 5: Escolha Seu Tipo de Mídia

O próximo passo é escolher seu tipo de mídia. Você pode criar um pendrive USB inicializável ou baixar um arquivo ISO.

Se escolher criar um pendrive USB inicializável, precisará de um pendrive com pelo menos 8 GB de espaço. A Ferramenta de Criação de Mídia formatará automaticamente o pendrive e copiará os arquivos necessários.

Se escolher baixar um arquivo ISO, a Ferramenta de Criação de Mídia fará o download do arquivo e o salvará no seu computador. Você pode então usar uma ferramenta de terceiros para criar um pendrive USB inicializável ou gravar o ISO em um DVD.

### Passo 6: Baixe o Arquivo ISO

Se você escolheu baixar um arquivo ISO, a Ferramenta de Criação de Mídia começará o download. Isso pode levar algum tempo, dependendo da velocidade da sua conexão com a internet.

Quando o download for concluído, a ferramenta verificará o arquivo para garantir que seja um ISO limpo.

### Passo 7: Verifique o Arquivo ISO

Verificar o arquivo ISO é um passo essencial para garantir que o arquivo baixado está limpo e não foi modificado. Para verificar o arquivo, você pode usar uma ferramenta como [HashCalc](https://www.slavasoft.com/hashcalc/) ou [Utilitário de Verificação MD5 & SHA](https://raylin.wordpress.com/downloads/md5-sha-1-checksum-utility/).

Depois de baixar e instalar a ferramenta de verificação, abra-a e selecione o arquivo ISO que você baixou. A ferramenta calculará o valor hash do arquivo e o comparará com o valor hash fornecido pela Microsoft na página de download do Windows. Se os valores hash coincidirem, o arquivo ISO está limpo e pode ser usado para instalar o Windows.

## Parte 2: Instalando o Windows a partir de um ISO Limpo

Depois de ter um arquivo ISO limpo do Windows, você pode usá-lo para instalar o Windows no seu computador. Aqui estão os passos a seguir:

### Passo 1: Crie a Mídia de Instalação

Antes de instalar o Windows a partir do arquivo ISO, você precisa criar a mídia de instalação. Você pode fazer isso usando um pendrive USB inicializável ou um DVD.

Para criar um pendrive USB inicializável, você pode usar uma ferramenta como [Rufus](https://rufus.ie/) ou [Windows USB/DVD Download Tool](https://www.microsoft.com/en-us/download/windows-usb-dvd-download-tool). Basta conectar o pendrive, abrir a ferramenta e seguir as instruções para criar o pendrive inicializável.

Se preferir usar um DVD, pode usar uma ferramenta como [ImgBurn](https://www.imgburn.com/) ou [CDBurnerXP](https://cdburnerxp.se/en/home). Insira o DVD, abra a ferramenta e siga as instruções para gravar o arquivo ISO no DVD.

### Passo 2: Inicialize a partir da Mídia de Instalação

Depois de criar a mídia de instalação, você precisa inicializar seu computador a partir dela. Para isso, pode ser necessário alterar a ordem de boot no BIOS ou firmware UEFI do seu computador.

Para entrar no BIOS ou firmware UEFI, reinicie seu computador e pressione a tecla que aparece na tela. Normalmente é F2, F10 ou Del. Uma vez no BIOS ou firmware UEFI, procure o menu "Boot" e altere a ordem de boot para que sua mídia de instalação fique no topo da lista.

### Passo 3: Instale o Windows

Quando seu computador inicializar a partir da mídia de instalação, você verá a tela de configuração do Windows. Siga as instruções para instalar o Windows no seu computador.

Você será solicitado a selecionar seu idioma, fuso horário e layout do teclado. Depois, será solicitado a inserir sua chave do produto. Se não tiver uma chave do produto, pode escolher a opção "Não tenho uma chave do produto" e continuar com a instalação. Você poderá ativar o Windows depois que ele estiver instalado.

Em seguida, será solicitado que você selecione o tipo de instalação. Escolha a opção "Personalizada" para fazer uma instalação limpa.

Você será solicitado a selecionar a partição onde deseja instalar o Windows. Se estiver instalando o Windows em um computador novo ou em um computador com um disco rígido vazio, verá espaço não alocado. Selecione o espaço não alocado e clique em "Avançar" para criar uma nova partição e instalar o Windows.

Quando a instalação for concluída, o Windows será reiniciado e você será solicitado a configurar sua conta de usuário.

## Verificações atuais para uma instalação limpa

A Microsoft publica as opções atuais de download do Windows 11 na página de [download do Windows 11](https://www.microsoft.com/en-us/software-download/windows11). Em 10 de outubro de 2026, ela lista o Windows 11 2026 Update, versão 26H2. A página de [ISO do Windows 10](https://www.microsoft.com/en-us/software-download/windows10iso) ainda oferece a mídia 22H2.

O suporte ao Windows 10 terminou em 14 de outubro de 2025. A Microsoft não fornece mais atualizações de recursos nem correções de segurança gratuitas. Para uma nova implantação, escolha o Windows 11 se o hardware atender aos requisitos. Use o Windows 10 quando houver uma necessidade conhecida de compatibilidade e consulte as [orientações sobre o fim do suporte](https://support.microsoft.com/en-us/windows/deployment/updates-lifecycle/windows-10-support-has-ended-on-october-14-2025) e a opção Consumer Extended Security Updates.

| Verificação | Windows 10 | Windows 11 |
|---|---|---|
| Arquitetura | Mídia de 32 ou 64 bits compatível com a CPU | CPU de 64 bits obrigatória |
| Firmware | Confira os requisitos do fabricante | Compatível com UEFI e Secure Boot |
| Hardware confiável | Os requisitos variam conforme o dispositivo | TPM 2.0 obrigatório |
| Suporte em 10 de outubro de 2026 | Encerrado, opções ESU limitadas | A página atual lista a versão 26H2 |

Antes de apagar o disco:

1. Faça backup de arquivos, exportações do navegador, chaves de recuperação e licenças. A instalação personalizada não preserva a instalação antiga quando você exclui partições.
2. Confirme o disco de destino e anote a capacidade. Se possível, desconecte os demais discos para reduzir o risco de selecionar o disco errado.
3. Para o Windows 11, confirme UEFI, suporte a Secure Boot, TPM 2.0, pelo menos 4 GB de memória e 64 GB de armazenamento. Consulte os [requisitos do Windows 11](https://learn.microsoft.com/en-us/windows/whats-new/windows-11-requirements).
4. Crie a mídia USB com arquivos oficiais da Microsoft. Espelhos de terceiros acrescentam um risco de integridade da origem.
5. Se baixar um ISO diretamente, compare o SHA-256 com um valor confiável do mesmo editor. No PowerShell, execute:

```powershell
Get-FileHash .\Win.iso -Algorithm SHA256
```

As páginas de ISO da Microsoft mostram os valores SHA-256 após a seleção da edição e do idioma. Compare o valor da arquitetura, idioma e versão exatos. O hash confirma a correspondência com o arquivo publicado, mas não a autenticidade quando não há um valor confiável do editor.

Quando a instalação chegar à área de trabalho, instale firmware e drivers de rede do fabricante, execute o Windows Update até não haver mais atualizações, confirme que o Microsoft Defender está ativo e ative o BitLocker quando o hardware e a edição oferecerem suporte. Guarde a chave de recuperação em outro local protegido. Consulte também [Reinstalar o Windows com a mídia de instalação](https://support.microsoft.com/en-us/windows/deployment/install-upgrade/reinstall-windows-with-the-installation-media).

### Verifique UEFI, Secure Boot e TPM

No Windows existente, execute `msinfo32`. Confirme `BIOS Mode` como `UEFI` e `Secure Boot State` como `On`. Execute `tpm.msc` e confira a versão 2.0. A Microsoft inclui UEFI, capacidade Secure Boot e TPM 2.0 nos requisitos mínimos do Windows 11.

Para confirmar separadamente a atualização dos certificados, [verifique os certificados de Inicialização Segura de 2023 no Windows 11 (em inglês)](https://simeononsecurity.com/articles/windows-11-secure-boot-2023-certificates/) na Segurança do Windows ou no Visualizador de Eventos.

Se o firmware usar Legacy ou CSM, faça backup antes de alterar a configuração. A mudança pode impedir a inicialização atual. Para instalar o Windows 11, escolha no menu de inicialização a entrada USB iniciada por `UEFI:`. Se a instalação pedir uma mudança temporária no Secure Boot, siga as instruções do fabricante e reative-o depois.

### Escolha o caminho de instalação

A página do Windows 11 oferece Installation Assistant, Media Creation Tool e ISO x64 com várias edições. Use o Media Creation Tool para criar uma mídia USB simples. Use o ISO para salvar o arquivo, criar mídia com Rufus ou manter uma cópia para máquina virtual. A chave do produto ou licença digital seleciona a edição correspondente.

A página do Windows 10 oferece Media Creation Tool e download direto do ISO. O Media Creation Tool do Windows 11 cria mídia x64, não Arm64. Para um dispositivo Arm compatível, use a opção Arm64 da página Microsoft.

Se Rufus ou outro gravador pedir o esquema de partição, escolha GPT e UEFI para um Windows 11 moderno. Confirme a unidade USB antes de começar. A gravação apaga a unidade selecionada.

### Ativação e correspondência da edição

A ativação exige licença digital ou chave de produto de 25 caracteres. Ao reinstalar, escolha `I don't have a product key` se o dispositivo já tiver licença digital. Instale a mesma edição da licença, como Home ou Pro. Outra edição exige licença válida ou chave própria. Confira a ativação em `Settings > System > Activation` no Windows 11 ou `Settings > Update & Security > Activation` no Windows 10. Consulte [Ativar o Windows](https://support.microsoft.com/en-us/windows/activation/activate-windows).

O Windows 11 Home e o Windows 11 Pro para uso pessoal exigem acesso à internet e uma conta Microsoft durante a configuração inicial. Prepare o acesso à conta antes. Um dispositivo novo sem licença digital precisa de chave válida ou da compra de uma licença após a instalação.

### Proteção na primeira inicialização

Antes de instalar aplicativos comuns:

1. Execute o Windows Update, reinicie e verifique novamente até não haver mais atualizações.
2. Instale firmware e drivers de chipset, armazenamento, vídeo e rede do fabricante do computador ou da placa-mãe.
3. Abra a Segurança do Windows. Confira Proteção contra vírus e ameaças, Firewall e proteção de rede e Controle de aplicativos e navegador. Consulte [Segurança do dispositivo](https://support.microsoft.com/en-us/windows/security/windows-security/device-security-in-the-windows-security-app).
4. Em Segurança do dispositivo, confira Secure Boot e o processador de segurança. Ative Integridade da memória após verificar drivers incompatíveis.
5. Ative Criptografia do dispositivo ou BitLocker quando houver suporte. A Criptografia do dispositivo abrange mais edições, incluindo alguns dispositivos Home. O BitLocker Drive Encryption está disponível em Pro, Enterprise e Education. Guarde a chave fora do computador e confira onde ela está nas orientações sobre a [chave de recuperação BitLocker](https://support.microsoft.com/en-us/windows/security/encryption/find-your-bitlocker-recovery-key).
6. Use uma conta padrão no dia a dia quando houver acesso de administrador separado. Reserve esse acesso para instalar software e alterar o sistema.
7. Instale aplicativos de fontes Microsoft ou do fornecedor. Remova utilitários e extensões não usados. Ative as atualizações dos aplicativos quando disponíveis.

Em dispositivos gerenciados, consulte a [documentação de segurança do Windows](https://learn.microsoft.com/en-us/windows/security/) e aplique a linha de base adequada após testá-la com os aplicativos empresariais.

## Problemas comuns

| Problema | Ação |
|---|---|
| O USB não aparece | Abra o menu de inicialização de uso único, escolha a entrada USB `UEFI:` e consulte as instruções do fabricante. |
| O Windows 11 rejeita o dispositivo | Confira CPU, UEFI, Secure Boot, TPM 2.0, memória e armazenamento. Não contorne os requisitos se precisar de suporte Microsoft e elegibilidade a atualizações. |
| A ativação falha | Conecte à internet, entre na conta associada à licença digital e confirme a edição instalada. |
| Os valores SHA-256 diferem | Não use o ISO. Baixe-o novamente da Microsoft e compare idioma, arquitetura e versão exatos. |
| O Windows fica sem rede | Em outro dispositivo, baixe o driver de rede do fabricante do computador ou da placa-mãe e instale-o por mídia removível. |

## Conclusão

uma instalação limpa do Windows, um sistema ativado e uma primeira inicialização mais segura. Use a mídia oficial da Microsoft, combine licença e edição, verifique o ISO e proteja a chave de recuperação antes de apagar o disco.
