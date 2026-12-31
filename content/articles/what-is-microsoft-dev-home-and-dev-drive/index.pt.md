---
title: "Fim do suporte ao Dev Home e configuração do Dev Drive no Windows 11"
date: 2023-06-15
lastmod: 2026-12-31
toc: true
draft: false
description: "A Microsoft encerrou o suporte ao Dev Home em maio de 2025. Configure o Dev Drive nas Configurações do Windows 11."
tags: ["Dev Home", "Dev Drive", "desenvolvimento para Windows", "fluxo de trabalho de desenvolvimento", "widgets personalizáveis", "configuração da máquina", "integração com GitHub", "armazenamento otimizado", "desenvolvedores Windows", "fluxo de trabalho simplificado", "gestão de código", "monitoramento de projetos", "otimização do armazenamento", "ferramentas de desenvolvimento", "produtividade de desenvolvedores", "ambiente Windows", "formato de volume ReFS", "otimização de desempenho", "desempenho do sistema de arquivos", "repositórios GitHub", "solução de armazenamento", "Windows 11", "gestão de armazenamento", "colaboração eficiente", "recursos de desenvolvimento", "ferramentas de produtividade", "Windows Dev Docs", "eficiência de desenvolvimento", "otimização do fluxo de trabalho", "ambiente de desenvolvimento Windows"]
cover: "/img/cover/A_cartoon_illustration_depicting_a_developer_working.webp"
coverAlt: "Ilustração em estilo de desenho animado de um desenvolvedor trabalhando no computador."
coverCaption: ""
---

A Microsoft encerrou o suporte ao Dev Home em maio de 2025. O Dev Drive continua disponível no Windows 11. Você pode criá-lo nas **Configurações do Windows** sem instalar o Dev Home.

{{< section-alias "dev-drive-armazenamento-aprimorado-para-desenvolvedores-windows" "principais-recursos-do-dev-drive" >}}

## Configure o Dev Drive nas Configurações do Windows 11

O Dev Drive é um volume de armazenamento baseado no ReFS (Resilient File System), otimizado para tarefas de desenvolvimento. Você precisa do Windows 11 build 22621.2338 ou posterior, de permissões de administrador local e de pelo menos 50 GB de espaço livre em disco. A Microsoft indica 8 GB de memória como mínimo e recomenda 16 GB.

1. Abra **Configurações** > **Sistema** > **Armazenamento** > **Configurações avançadas de armazenamento** > **Discos e volumes**. Selecione **Criar Dev Drive**.
2. Selecione **Criar novo VHD** para configurar um disco rígido virtual sem redimensionar uma partição. Insira um nome, escolha uma pasta no seu perfil de usuário e defina uma capacidade de pelo menos 50 GB. A Microsoft recomenda o formato **VHDX** e o tipo **Expansão dinâmica**. Siga as instruções na tela para criar o volume.
3. No Explorador de Arquivos, abra **Este Computador** e confirme que a nova unidade aparece. Use-a para repositórios de código-fonte, caches de pacotes e arquivos gerados pela compilação. Mantenha aplicativos como o editor na unidade habitual.

Para usar uma partição física, escolha **Redimensionar um volume existente** para liberar espaço ou selecione a opção de espaço não alocado no disco, se ela aparecer. Você precisa de pelo menos 50 GB de espaço não alocado. Faça backup dos arquivos antes de redimensionar o volume. Defina o rótulo, a letra da unidade e o tamanho do novo volume. O Windows identifica o novo volume como Dev Drive durante a formatação. O Windows não oferece suporte à conversão direta de um volume existente. Reformatar um volume apaga seu conteúdo.

Se a opção **Criar Dev Drive** não aparecer, verifique se há atualizações do Windows e reinicie o computador. Em um computador gerenciado pela empresa, pergunte ao administrador se a política permite o uso do Dev Drive.

{{< section-alias "dev-home-a-central-de-controle-para-desenvolvedores-windows" "principais-recursos-do-dev-home" >}}

## Para que servia o Dev Home

O Dev Home era um painel para desenvolvedores no Windows. Seus widgets mostravam a atividade da CPU, da GPU, da memória, da rede e do GitHub. As ferramentas de configuração do computador ajudavam a instalar aplicativos, clonar repositórios, aplicar uma configuração do WinGet e criar um Dev Drive. O [vídeo de lançamento de 2023](https://www.youtube.com/watch?v=bC-60KNgLuE) apresenta o antigo aplicativo Dev Home.

{{< youtube id="bC-60KNgLuE" >}}

{{< section-alias "conclusão" >}}

## Referências

- [Microsoft Learn: documentação arquivada do Dev Home](https://learn.microsoft.com/en-us/previous-versions/windows/dev-home/setup)
- [Microsoft Learn: configurar um Dev Drive no Windows 11](https://learn.microsoft.com/en-us/windows/dev-drive/)
