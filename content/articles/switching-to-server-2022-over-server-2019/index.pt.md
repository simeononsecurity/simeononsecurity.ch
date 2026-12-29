---
title: "Windows Server 2019 ou 2022 e quando avaliar o 2025"
date: 2023-02-08
lastmod: 2026-12-29
toc: true
draft: false
description: "Compare Windows Server 2019 e 2022, verifique as datas de suporte e escolha um caminho de atualização ou migração para sua carga de trabalho."
tags: ["Windows Server 2022", "Atualização", "Empresas", "Segurança", "Gerenciamento", "Automação", "Desempenho", "Escalabilidade", "Windows Server 2019"]
cover: "/img/cover/An_image_of_a_server_room_with_rows_of_servers_running.webp"
coverAlt: "Uma sala com fileiras de servidores que executam o Windows Server 2022. Os servidores estão bem organizados e iluminados, sugerindo uma infraestrutura de TI eficiente e bem mantida."
coverCaption: ""
---

## Introdução

Escolha uma versão para cada carga de trabalho. Mantenha o Windows Server 2019 temporariamente se uma dependência documentada impedir a atualização. Passe para 2022 se o fornecedor oferece suporte a essa versão e ainda não certificou a de 2025. Avalie primeiro 2025 em novas implantações ou cargas com suporte confirmado.

## Escolha entre 2019, 2022 e 2025

| Decisão | Quando escolher | Fim do suporte estendido da Microsoft |
| --- | --- | --- |
| Manter [2019](https://learn.microsoft.com/en-us/lifecycle/products/windows-server-2019) | Um aplicativo ou driver essencial impede a migração. Continue aplicando correções e marque uma data para migrar. | 9 de janeiro de 2029 |
| Migrar para [2022](https://learn.microsoft.com/en-us/lifecycle/products/windows-server-2022) | O fornecedor oferece suporte a 2022 e ainda não certificou 2025. | 14 de outubro de 2031 |
| Avaliar [2025](https://learn.microsoft.com/en-us/lifecycle/products/windows-server-2025) | A carga, o hardware e o fornecedor são compatíveis ou você planeja uma nova implantação. | 14 de novembro de 2034 |

[Datas de manutenção do Windows Server publicadas pela Microsoft](https://learn.microsoft.com/en-us/windows/release-health/windows-server-release-info#windows-server-major-versions-by-servicing-option)

## Recursos de segurança aprimorados

O Windows Server 2022 habilita o TLS 1.3 por padrão na camada de protocolo. Os aplicativos também precisam oferecer suporte. As proteções de núcleo seguro dependem de hardware, firmware, drivers e configuração compatíveis. Consulte as [novidades do Windows Server 2022](https://learn.microsoft.com/en-us/windows-server/get-started/whats-new-in-windows-server-2022).

## Gerenciamento e automação aprimorados

O Windows Admin Center também gerencia o Server 2019. Para o Server 2022, a Microsoft adicionou controles para inspecionar e habilitar os recursos de núcleo seguro disponíveis. Ensaie a automação de atualizações, backups e restaurações na versão de destino.

## Desempenho e escalabilidade aprimorados

A Microsoft informa até 48 TB de memória e 2.048 núcleos lógicos em hardware compatível com o Server 2022. Esses são limites do host. Meça a vazão e a latência da sua carga antes de prever ganho de desempenho.

## Verifique o caminho por função e tipo de implantação

Em um servidor sem cluster, a Microsoft lista atualizações in-loco de 2019 para 2022 ou diretamente para 2025 usando mídia de instalação. Confira função, edição, tipo de instalação e idioma na [matriz de atualização](https://learn.microsoft.com/en-us/windows-server/get-started/install-upgrade-migrate).

Em um cluster de failover, a atualização gradual do sistema operacional avança uma versão por vez, de 2019 para 2022 e daí para 2025. Confira o procedimento aplicável na [matriz de funções e recursos](https://learn.microsoft.com/en-us/windows-server/get-started/upgrade-migrate-roles-features). Use a atualização gradual apenas para cargas qualificadas, como Hyper-V em cluster ou Servidor de Arquivos de Escalabilidade Horizontal. Para clusters de failover no Azure Local, use o Lifecycle Manager.

A matriz de funções lista atualização in-loco e migração para Servidor DNS, Servidor DHCP e Servidor Web (IIS). Escolha a migração se precisar mover a função para outro host.

Para Active Directory Domain Services, a Microsoft prefere [adicionar um controlador de domínio novo e rebaixar o anterior](https://learn.microsoft.com/en-us/windows-server/identity/ad-ds/deploy/upgrade-domain-controllers). Para uma VM no Azure, siga o [procedimento de atualização de VMs do Azure](https://learn.microsoft.com/en-us/azure/virtual-machines/windows-in-place-upgrade) e confira o requisito de discos gerenciados.

## Conclusão

Avalie primeiro 2025 para cargas compatíveis. Use 2022 se houver exigência de compatibilidade e defina uma data de término para exceções de 2019. Antes de agendar, confirme o caminho, teste uma restauração e registre os critérios de reversão.
