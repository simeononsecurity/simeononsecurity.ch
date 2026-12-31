---
title: "Windows Server 2019 ou Azure: qual opção é a melhor para você?"
date: 2023-02-08
lastmod: 2026-12-31
toc: true
draft: false
description: "Compare a atualização para o Windows Server 2019 com a migração para o Azure em segurança, desempenho, integração, suporte e adequação."
tags: ["Atualização para o Server 2019", "Migração para o Azure", "Infraestrutura de TI", "Tecnologia empresarial", "Melhorias de segurança", "Melhorias de desempenho", "Integração com o Azure", "Suporte de longo prazo", "Escalabilidade", "Custo-benefício", "Maior confiabilidade", "Análise avançada", "Abordagem híbrida", "Infraestrutura de TI flexível e resiliente"]
cover: "/img/cover/An_image_of_a_server_room_with_racks_of_servers_on_one_side.webp"
coverAlt: "Imagem de uma sala de servidores, com racks de servidores de um lado e uma nuvem do outro, e uma pessoa no meio olhando para os dois lados."
coverCaption: ""
---

## Introdução:

No ambiente empresarial atual, que muda rapidamente, **as organizações buscam maneiras de melhorar sua infraestrutura de TI e acompanhar os avanços tecnológicos mais recentes**. Por isso, muitas precisam decidir se devem **atualizar o servidor atual ou migrar para uma solução em nuvem**. Este artigo apresenta motivos para considerar a atualização do servidor para o **Server 2019** ou a migração para o **Azure**.

### Critérios para a decisão

| Opção | Mais indicada para | Principal limitação |
| --- | --- | --- |
| **Server 2019** | Cargas de trabalho que exigem controle local, hardware existente ou baixa latência local | Você é responsável por atualizações, capacidade e recuperação de desastres. |
| **Azure** | Cargas de trabalho que exigem capacidade elástica ou serviços de plataforma gerenciados | É preciso avaliar os custos contínuos de uso, rede e transferência de dados. |
| **Híbrida** | Cargas de trabalho divididas entre dependências locais e serviços em nuvem | Identidade, caminhos de rede, monitoramento e planos de recuperação passam a ser responsabilidades compartilhadas. |

Documente as dependências das cargas de trabalho, as metas de recuperação, a localização dos dados e uma estimativa de custos para três anos antes de escolher um caminho.

Para uma nova implantação, compare com o [Windows Server 2025](https://learn.microsoft.com/en-us/lifecycle/products/windows-server-2025), que tem suporte estendido até 15 de novembro de 2034. Considere o 2019 se o fornecedor só certificar essa versão para o aplicativo. Registre a versão de destino aceita e verifique o [caminho de atualização](https://learn.microsoft.com/en-us/windows-server/get-started/install-upgrade-migrate) da versão atual e das funções do servidor antes de escolher uma atualização no local ou uma migração.

### Por que atualizar para o Server 2019?

1. **Segurança aprimorada**: O Server 2019 inclui várias melhorias de segurança que o tornam mais seguro que seu antecessor, o Server 2012. Por exemplo, ele inclui o **Windows Defender Advanced Threat Protection (ATP)**, uma solução abrangente que ajuda a proteger contra ameaças cibernéticas sofisticadas.

2. **Desempenho aprimorado**: O Server 2019 traz muitas melhorias de desempenho em relação ao Server 2012. Por exemplo, oferece suporte a tecnologias de armazenamento mais rápidas, como **NVMe**, e aprimora o suporte a cargas de trabalho de computação de alto desempenho.

3. **Melhor integração com o Azure**: O Server 2019 foi projetado para funcionar bem com o Azure, facilitando a migração de cargas de trabalho locais para a nuvem. Essa integração permite aproveitar a **escalabilidade e o custo-benefício do Azure** sem perder o controle da infraestrutura local.

4. **Suporte de longo prazo**: O suporte principal do [Windows Server 2019](https://learn.microsoft.com/en-us/lifecycle/products/windows-server-2019) terminou em 10 de janeiro de 2024. O suporte estendido fornece atualizações de segurança até 10 de janeiro de 2029. O suporte estendido do Windows Server 2012 e 2012 R2 terminou em 10 de outubro de 2023. O [cronograma das atualizações de segurança estendidas](https://learn.microsoft.com/en-us/windows-server/get-started/extended-security-updates-overview) indica 13 de outubro de 2026 como o fim do programa de três anos.

### Por que migrar para o Azure?

1. **Escalabilidade**: O Azure é uma plataforma de nuvem altamente escalável que permite aumentar a infraestrutura de TI de maneira rápida e fácil conforme as necessidades mudam. Isso ajuda as organizações a responder rapidamente às mudanças nos negócios sem se preocupar com os limites da infraestrutura local.

2. **Custo-benefício**: No Azure, a Microsoft mantém o hardware. Compare os custos de três anos de computação, licenças, armazenamento, backups, rede, transferência de dados e administração com os da opção local.

3. **Maior confiabilidade**: O Azure oferece serviços de alta disponibilidade e recuperação de desastres. Escolha a redundância para a carga, teste uma restauração e registre o tempo de recuperação. Pelo [modelo de responsabilidade compartilhada](https://learn.microsoft.com/en-us/azure/security/fundamentals/shared-responsibility), sua equipe ainda aplica as correções ao sistema operacional convidado das máquinas virtuais do Azure.

4. **Análise avançada**: O Azure inclui **ferramentas avançadas de análise**, como Azure Machine Learning e Azure Stream Analytics, que ajudam as organizações a obter insights dos dados com rapidez e facilidade. Isso pode ajudar a tomar decisões empresariais mais bem informadas e melhorar a competitividade geral.

### Por que não fazer as duas coisas?

Vale lembrar que as organizações não precisam escolher entre atualizar para o Server 2019 e migrar para o Azure. Muitas optam por ambos, pois as soluções se complementam e oferecem o melhor dos dois mundos. Por exemplo, uma organização pode executar aplicações empresariais críticas localmente no Server 2019 para ter mais controle e segurança, enquanto aproveita a escalabilidade e o custo-benefício do Azure para cargas de trabalho não críticas. Essa **abordagem híbrida permite aproveitar ao máximo os benefícios das duas soluções e criar uma infraestrutura de TI flexível e resiliente**, capaz de se adaptar às mudanças nas necessidades empresariais.

_________

## Conclusão:

As organizações devem considerar atualizar para o Server 2019 ou migrar para o Azure, pois ambas as soluções oferecem melhorias em segurança, desempenho, integração e suporte. Ao aproveitar a escalabilidade e o custo-benefício do Azure ou a segurança e o desempenho aprimorados do Server 2019, é possível melhorar a infraestrutura de TI e manter-se à frente da concorrência. Uma abordagem híbrida também permite aproveitar os benefícios das duas soluções e criar uma infraestrutura de TI flexível e resiliente, capaz de se adaptar
