---
title: "Instalar atualizações cumulativas de segurança no Windows"
date: 2023-03-22
lastmod: 2027-01-01
toc: true
draft: false
description: "Aprenda a instalar atualizações cumulativas de segurança no Windows e siga boas práticas para proteger o sistema contra ciberataques."
tags: ["Windows", "atualizações de segurança", "cibersegurança", "segurança do sistema", "Microsoft", "atualizações cumulativas", "gerenciamento de patches", "backup de dados", "Spectre Meltdown", "criptografia", "vulnerabilidades do sistema", "atualizações do sistema", "implantação de patches", "ambientes não produtivos", "configuração do sistema", "segurança de TI", "sistema de gerenciamento de patches", "varredura de vulnerabilidades", "notas de versão", "manutenção do sistema"]
cover: "/img/cover/best-practices-for-installing-security-patches-on-windows.webp"
coverAlt: "Um técnico de origens diversas está sentado à mesa, diante de um monitor que exibe a tela de atualização do Windows. Há dispositivos tecnológicos ao redor, em um ambiente escuro com detalhes azuis e verdes."
coverCaption: ""
---

**Instalar atualizações cumulativas de segurança no Windows**

A Microsoft publica **atualizações cumulativas de segurança** para corrigir vulnerabilidades do Windows. Escolha o pacote adequado à sua versão do Windows e à arquitetura do processador. Ele inclui as correções anteriores da base de manutenção e as novas.

## Por que instalar atualizações cumulativas de segurança

As **atualizações cumulativas de segurança** são essenciais para manter o Windows seguro. Elas corrigem vulnerabilidades e falhas de segurança que os invasores podem explorar. Deixar de instalar essas atualizações pode causar sérios problemas de segurança e violações de dados.

## Entenda as atualizações cumulativas de segurança

Uma **atualização cumulativa** evita instalar separadamente cada correção mensal anterior. A partir do Windows 11 24H2, a instalação pelo Microsoft Update Catalog ainda exige os pontos de verificação anteriores listados para a atualização de destino. Consulte o [guia da Microsoft sobre atualizações de ponto de verificação](https://learn.microsoft.com/en-us/windows/deployment/update/catalog-checkpoint-cumulative-updates).

______

## Etapas para instalar atualizações cumulativas de segurança

A instalação de uma **atualização cumulativa de segurança** no Windows exige algumas etapas simples:

1. **Procure atualizações:** abra **Configurações > Windows Update** no Windows 11 ou pesquise Windows Update no menu Iniciar. Selecione **Verificar se há atualizações**. Em um computador gerenciado, siga o cronograma da organização.

2. **Baixe e instale:** use o Windows Update se disponível. Ele resolve automaticamente os pré-requisitos dos pontos de verificação. Na instalação manual pelo catálogo, escolha a arquitetura correta e aplique, em ordem, os pontos necessários antes da atualização de destino.

3. **Reinicie:** Quando a instalação terminar, reinicie o computador para aplicar as atualizações. Faça isso mesmo que o Windows não solicite uma reinicialização, pois algumas atualizações só entram em vigor depois dela.

4. **Verifique a atualização instalada:** no Windows 11, abra **Configurações > Windows Update > Histórico de atualizações** e procure o número KB. Pesquise **`winver`** no menu Iniciar e compare o build em execução com a entrada da sua versão no [histórico de versões do Windows 11 da Microsoft](https://learn.microsoft.com/en-us/windows/release-health/windows11-release-information). As [perguntas frequentes sobre o Windows Update](https://support.microsoft.com/en-us/windows/deployment/updates-lifecycle/windows-update-faq) mostram o caminho do menu.

**Exemplo prático.** [KB5066835](https://support.microsoft.com/help/5066835) corresponde ao build **26100.6899** no Windows 11 24H2 e ao **26200.6899** no 25H2. Se houver uma atualização cumulativa mais recente instalada, confira o KB e o build dela na mesma tabela. Se o dispositivo ainda estiver abaixo do build previsto para sua versão, anote o build instalado, o KB de destino e eventuais erros no histórico antes de tentar novamente.

**Leia as notas da versão** para identificar recursos ou configurações com etapas adicionais. Para mitigar Spectre e Meltdown, consulte o [guia da Microsoft para clientes Windows](https://support.microsoft.com/en-us/topic/kb4073119-windows-client-guidance-for-it-pros-to-protect-against-speculative-execution-side-channel-vulnerabilities-35820a8a-ae13-1299-88cc-357f104f5b11) sobre as configurações de registro aplicáveis e o impacto no desempenho.

Essas etapas ajudam a manter o Windows atualizado com os patches de segurança mais recentes e a proteger o sistema contra ameaças cibernéticas.

______

## Boas práticas para instalar atualizações cumulativas de segurança

Siga estas boas práticas para instalar corretamente as **atualizações cumulativas de segurança**.

### Leia as informações dos patches

Antes de instalar uma **atualização cumulativa de segurança**, leia com atenção as **notas de versão**. Elas trazem informações importantes sobre o patch, como problemas conhecidos, requisitos do sistema e pré-requisitos. Assim, você pode confirmar a compatibilidade do patch e evitar problemas durante a instalação.

Por exemplo, a **atualização de março de 2021 do Windows 10** [KB5000802](https://support.microsoft.com/help/5000802) causava falhas ao imprimir em determinadas impressoras de alguns aplicativos nas versões 2004 e 20H2. O registro de problemas conhecidos descreve a falha e a atualização corretiva da Microsoft.

**Alguns patches exigem configurações adicionais ou alterações depois da instalação.** As notas de versão de cada atualização incluem essas informações. Siga as instruções com atenção para instalar e configurar o patch corretamente.

Em resumo, ler as notas de versão antes de instalar uma atualização cumulativa de segurança é uma etapa importante. Isso ajuda a evitar problemas e a instalar a atualização corretamente.```

### Patches cumulativos

Confira o **canal de atualização** antes de planejar uma instalação manual. O Windows Update ou o WSUS resolve os pontos de verificação. No Microsoft Update Catalog, abra a janela de download da atualização de destino e identifique os pontos anteriores antes de montar o pacote offline.

**Mesmo assim, confira as notas de versão de cada patch para confirmar que todos os patches anteriores estão incluídos.** Geralmente estão, mas pode haver exceções. Um patch lançado depois da última atualização cumulativa talvez não esteja incluído na mais recente e precise ser instalado separadamente.

**Confira separadamente as alterações de configuração.** As notas mais recentes podem omitir configurações antigas ainda necessárias, como as de registro para algumas mitigações de Spectre e Meltdown. Consulte as orientações originais dos recursos usados.

Os patches cumulativos costumam incluir todas as atualizações de segurança e patches anteriores. Mesmo assim, confira as notas de versão para confirmar que seu sistema está protegido.

### Requisitos adicionais

Confira os **requisitos adicionais** antes da implantação. As configurações aplicáveis a Spectre e Meltdown dependem da vulnerabilidade e da configuração do sistema. Teste o efeito no desempenho em um dispositivo representativo.

**Para evitar problemas, confira as notas de versão e cumpra os requisitos adicionais.** Eles podem envolver novas configurações ou alterações nas existentes. Entenda como seu sistema funciona antes de modificá-lo.

Conhecer os requisitos adicionais de uma **atualização cumulativa de segurança** ajuda a manter o sistema protegido. Reserve tempo para ler as notas de versão e entender os requisitos.

### Faça backup dos dados

É uma boa prática fazer backup dos dados antes de instalar atualizações ou patches, especialmente **atualizações cumulativas de segurança**. Elas podem afetar bastante o sistema. Se algo der errado durante a instalação, você poderá recuperar os dados usando o backup.

Você pode fazer backup em um disco rígido externo, em um serviço de armazenamento em nuvem como Dropbox ou Google Drive, ou com um programa como Acronis ou EaseUS. Independentemente do método, crie um backup completo do sistema e dos dados e guarde-o em um local seguro.

Também é recomendável criar um ponto de restauração antes de instalar o patch. Ele é uma captura da configuração e das definições do sistema e permite voltar a um estado anterior se ocorrer algum problema.

Fazer backup dos dados e criar um ponto de restauração antes de instalar uma **atualização cumulativa de segurança** ajuda a proteger o sistema e os dados em caso de problemas durante a instalação.

### Instale patches regularmente

Instale **atualizações cumulativas de segurança** regularmente para manter o sistema protegido. Esses patches corrigem novas vulnerabilidades e falhas de segurança.

Por exemplo, em 2021 a Microsoft lançou vários patches para corrigir a vulnerabilidade PrintNightmare. Ela permitia que invasores assumissem remotamente o controle do sistema de uma vítima. A instalação do patch da Microsoft protegia contra esse tipo de ataque.

A instalação rápida dos patches mantém o sistema atualizado com as medidas de segurança mais recentes. Isso ajuda a evitar possíveis ataques e a manter o sistema funcionando bem.

### Teste em um ambiente que não seja de produção

Teste **atualizações cumulativas de segurança** em um ambiente que não seja de produção antes de instalá-las em produção. Isso ajuda a identificar possíveis problemas causados pelo patch.

Por exemplo, suponha que você tenha um aplicativo web em produção. Antes de instalar um novo patch de segurança, teste-o em um ambiente que não seja de produção para confirmar que ele não causa problemas de compatibilidade ou desempenho.

Os testes em um ambiente que não seja de produção permitem identificar e corrigir problemas antes que afetem o aplicativo em uso. Isso reduz o risco de indisponibilidade ou perda de dados causada por um patch não testado.

Testar em um ambiente que não seja de produção ajuda a garantir que o patch não prejudique o ambiente de produção.

### Use um sistema de gerenciamento de patches

Um **sistema de gerenciamento de patches** é uma ferramenta automatizada que ajuda a gerenciar e implantar **atualizações cumulativas de segurança** em vários sistemas. Ele automatiza a implantação e reduz o tempo e o esforço necessários para manter os sistemas atualizados.

Use o **Microsoft Configuration Manager** (antigo SCCM) para implantar atualizações pelo console central. Configure e sincronize um ponto de atualização de software e aguarde a verificação e o relatório de status dos clientes. Confira as atualizações instaladas e os erros de verificação na coleção piloto antes de ampliar a implantação.

Um sistema de gerenciamento de patches oferece vários benefícios, como:

- **Implantação automática de patches:** automatiza a implantação e reduz o tempo e o esforço necessários para manter os sistemas atualizados.
- **Gerenciamento centralizado:** oferece um console central para acompanhar e implantar patches em vários sistemas.
- **Relatórios e conformidade:** ajuda a confirmar que os sistemas estão atualizados e em conformidade com as políticas de segurança.

Um sistema de gerenciamento de patches simplifica a implantação e ajuda a manter todos os sistemas atualizados, reduzindo o risco de violações de segurança e indisponibilidade.```

______

## Conclusão

Instalar **atualizações cumulativas de segurança** no Windows é essencial para proteger o sistema. Siga as etapas e boas práticas deste artigo para instalar as atualizações corretamente e manter o sistema atualizado. Sempre faça backup dos dados antes de instalar atualizações e teste os patches regularmente em um ambiente que não seja de produção antes de implantá-los em produção. Essas práticas reduzem o risco de ciberataques e ajudam a manter o sistema seguro.

## Referências:

[1] Microsoft. (2021, 12 de janeiro). Security Update Guide. Acessado em 22 de março de 2023 em https://msrc.microsoft.com/update-guide/

[2] Microsoft. Introdução às atualizações de software no Configuration Manager. https://learn.microsoft.com/en-us/intune/configmgr/sum/understand/software-updates-introduction

[3] Acronis. (2022). Acronis True Image. Acessado em 22 de março de 2023 em https://www.acronis.com/en-us/products/true-image/

[4] EaseUS. (2022). Todo Backup. Acessado em 22 de março de 2023 em https://www.easeus.com/backup-software/

[5] National Institute of Standards and Technology. (2022, 10 de fevereiro). Guide to Enterprise Patch Management Technologies. Acessado em 22 de março de 2023 em https://nvlpubs.nist.gov/nistpubs/SpecialPublications/NIST.SP.800-40r3.pdf

[6] National Cyber Security Centre. (2021). 10 Steps to Cyber Security. Acessado em 22 de março de 2023 em https://www.ncsc.gov.uk/guidance/10-steps-to-cyber-security
