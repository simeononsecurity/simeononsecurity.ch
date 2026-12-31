---
title: "VMware vs Hyper-V vs Proxmox: Virtualização Comparada"
date: 2023-11-25
toc: true
draft: false
description: Descubra a comparação fácil entre VMware ESXi, Citrix XenServer, Hyper-V, Proxmox VE e XCP-NG e escolha sua solução ideal de virtualização para o sucesso empresarial.
genre:
- Tecnologia
- Virtualização
- Infraestrutura de TI
- Virtualização de Servidores
- Software Empresarial
- Computação em Nuvem
- Soluções para Data Center
- Virtualização Open Source
- Gerenciamento de Máquinas Virtuais
- Comparação de Virtualização
tags:
- VMware ESXi
- Citrix XenServer
- Hyper-V
- Comparação de Virtualização
- Plataformas de Virtualização
- Virtualização de Servidores
- Infraestrutura de TI
- Software Empresarial
- Computação em Nuvem
- Soluções para Data Center
- Proxmox VE
- XCP-NG
- Desempenho da Virtualização
- Gerenciamento de Virtualização
- Casos de Uso da Virtualização
- Recursos de Virtualização
- Custos de Virtualização
- Soluções de Virtualização
- VMware versus Citrix e Microsoft
- Virtualização KVM
- Contêineres Linux
- Soluções VDI
- Virtualização para Empresas
- Benefícios da Virtualização
- Eficiência de TI
- Ferramentas de Virtualização
- Escolhendo uma Plataforma de Virtualização
- Virtualização Open Source
- Licenciamento de Virtualização
cover: /img/cover/virtualization-server-comparison.webp
coverAlt: Uma torre de servidor de computador, uma nuvem e uma caixa de ferramentas simbolizando as opções VMware ESXi, Citrix XenServer e Hyper-V.
coverCaption: 'Escolha com Sabedoria: Seu Sucesso em Virtualização Começa Aqui.'
lastmod: 2026-12-31
---

**VMware ESXi versus Citrix XenServer, Hyper-V, Proxmox e XCP-NG**

**Virtualização** é uma pedra angular da infraestrutura moderna de TI, oferecendo às empresas a **flexibilidade** e **eficiência** necessárias para prosperar em um cenário digital em rápida evolução. Entre as inúmeras soluções de virtualização disponíveis, **VMware ESXi**, **Citrix XenServer**, **Hyper-V**, **Proxmox** e **XCP-NG** estão entre as escolhas mais populares. Neste artigo, compararemos essas plataformas de virtualização em termos de **recursos**, **desempenho** e adequação para diversos casos de uso.

## Introdução

**Virtualização** permite que organizações executem **múltiplas máquinas virtuais (VMs)** em um único servidor físico, **otimizando o uso de recursos** e **reduzindo custos de hardware**. Vamos analisar a comparação dessas **cinco soluções de virtualização proeminentes**:

### **VMware ESXi**

**VMware ESXi**, desenvolvido pela [VMware](https://www.vmware.com/products/esxi.html), é uma plataforma de virtualização de destaque, reconhecida por seu desempenho consistente e vasta gama de recursos. Renomada em ambientes empresariais, oferece um impressionante conjunto de funcionalidades, incluindo o inovador **vMotion** para migrações ao vivo de VMs sem interrupção, **Distributed Resource Scheduler (DRS)** para otimização de recursos e **High Availability (HA)** para garantir tolerância a falhas em ambientes críticos.

{{< youtube id="B_H3TJlbEiw" >}}

Além disso, a VMware garante aos usuários acesso a documentação abrangente e suporte robusto para o ESXi, tornando-o uma escolha confiável para organizações que desejam aprimorar sua infraestrutura de virtualização.

### **Citrix XenServer**

**Citrix XenServer**, uma plataforma de virtualização open source, é reconhecida por sua interface amigável e ferramentas de gerenciamento eficientes. Destaca-se com recursos como **XenMotion** para migração suave de VMs e **XenCenter** para gerenciamento centralizado. Notavelmente, a Citrix enfatiza soluções de infraestrutura de desktop virtual (VDI), tornando o **XenServer** uma escolha popular para organizações que buscam implementar ambientes VDI robustos.

{{< youtube id="X8A7YZLGxwM" >}}

Para mais informações e recursos detalhados, você pode explorar [Citrix XenServer](https://www.citrix.com/en-in/products/citrix-hypervisor/).


### **Hyper-V**

**Hyper-V da Microsoft** é uma solução de virtualização robusta, integrada de forma fluida ao **Windows Server**. Apresenta uma alternativa econômica, especialmente atraente para empresas profundamente inseridas no ecossistema Microsoft. O Hyper-V vem equipado com recursos essenciais como **Hyper-V Replica**, que oferece um mecanismo sólido de recuperação de desastres, e **Windows PowerShell**, auxiliando entusiastas da automação. Esta plataforma de virtualização é uma excelente escolha para organizações que buscam integração perfeita com sua infraestrutura centrada em Windows.

{{< youtube id="Em7zAMMrd70" >}}

Para mais informações e recursos detalhados, você pode explorar [Microsoft Hyper-V](https://learn.microsoft.com/en-us/windows-server/virtualization/hyper-v/hyper-v-technology-overview).

### **Proxmox Virtual Environment (Proxmox VE)**

**Proxmox Virtual Environment (Proxmox VE)** apresenta uma solução inovadora de virtualização, combinando duas tecnologias poderosas: **KVM (Kernel-based Virtual Machine)** para implantação robusta de máquinas virtuais e **LXC (Linux Containers)** para conteinerização leve e eficiente. Essa abordagem distinta permite aos usuários aproveitar as capacidades tanto de VMs quanto de contêineres em uma única plataforma unificada. O Proxmox VE facilita o gerenciamento com sua intuitiva **interface web de gerenciamento** e reforça a confiabilidade com suporte a **clustering**, garantindo **alta disponibilidade** dos recursos.

{{< youtube id="GMAvmHEWAMU" >}}

Para mais informações e recursos detalhados, você pode explorar [Proxmox VE](https://www.proxmox.com/proxmox-ve).

### **XCP-NG**

**XCP-NG**, uma plataforma de virtualização open source, baseia-se na fundação do **XenServer** para oferecer uma alternativa totalmente open source, equipada com recursos semelhantes à oferta proprietária da Citrix. Notável por sua compatibilidade fluida com cargas de trabalho XenServer, o XCP-NG possui uma interface web amigável que simplifica o gerenciamento da virtualização. Surge como uma escolha atraente para organizações que buscam soluções de virtualização econômicas, garantindo liberdade de dependência de fornecedores.

{{< youtube id="XLQp_jI5vNs" >}}

Para uma visão mais detalhada e acesso ao XCP-NG, você pode visitar o [site do XCP-NG](https://xcp-ng.org/).

## Comparação de Recursos

Vamos comparar essas plataformas de virtualização com base nos principais recursos:

| Recurso | VMware ESXi | Citrix XenServer | Hyper-V | Proxmox VE | XCP-NG |
|------------------------------------|-------------------|-------------------|-------------------|-------------------|-------------------|
| **Desempenho e Escalabilidade** | | | | | |
| Alto Desempenho | ✔️ | ✔️ | ✔️ | ✔️ | ✔️ |
| Escalabilidade | ✔️ | ✔️ | ✔️ | ✔️ | ✔️ |
| Licenciamento Necessário para Recursos Avançados | ✔️ | Alguns recursos | Não | Não | Não |
| **Gerenciamento e Facilidade de Uso** | | | | | |
| Interface Amigável | Curva de Aprendizado | Amigável | Integração com Windows | Amigável | Amigável |
| Ferramentas Avançadas de Gerenciamento | ✔️ | ✖️ | Automação PowerShell | Interface Web | Interface Web |
| **Licenciamento e Custos** | | | | | |
| Versão Gratuita Disponível | Fora de produção (8.0 U3e) | Básico Open-Source | Incluído com Windows Server | Open-Source | Open-Source |
| Custos de Licenciamento | ✔️ | Pago (Avançado) | Sem Custo Adicional | Sem Custo Adicional | Sem Custo Adicional |
| **Casos de Uso** | | | | | |
| Grandes Empresas | ✔️ | ✖️ | ✖️ | ✔️ | ✔️ |
| Soluções VDI | ✖️ | ✔️ | ✖️ | ✖️ | ✖️ |
| Ambientes Centrado em Windows | ✖️ | ✖️ | ✔️ | ✖️ | ✖️ |
| VMs e Contêineres | ✖️ | ✖️ | ✖️ | ✔️ | ✔️ |
| Implantação Pequena a Média | ✖️ | ✔️ | ✖️ | ✖️ | ✔️ |


### **Desempenho e Escalabilidade**

Ao avaliar plataformas de virtualização, **desempenho** e **escalabilidade** são considerações críticas. Vamos analisar como cada uma dessas plataformas se destaca nesses aspectos:

- **VMware ESXi:** **VMware ESXi** é renomado por seu **desempenho excepcional** e **escalabilidade impressionante**. É uma escolha principal para cargas de trabalho intensivas em recursos, gerenciando com facilidade **grandes clusters de servidores**. Por exemplo, o ESXi pode lidar eficientemente com bancos de dados, sites de alto tráfego ou aplicações de análise de dados sem dificuldades.

- **Citrix XenServer:** O XenServer oferece **desempenho sólido** e **escalabilidade**, posicionando-se como uma opção versátil para muitas aplicações. Embora tenha um desempenho admirável em vários cenários, é importante notar que alguns **recursos avançados podem exigir licenciamento**, o que pode afetar o custo total para casos de uso específicos.

- **Hyper-V:** **Hyper-V** entrega **desempenho confiável**, especialmente quando **integrado a ambientes Windows**. Ele se destaca em acomodar cargas de trabalho exigentes, tornando-o adequado para empresas fortemente investidas em tecnologias Microsoft. Contudo, vale mencionar que, em certos cenários, pode apresentar **limitações** em comparação ao VMware ESXi.

- **Proxmox VE:** O Proxmox VE impressiona com seu **desempenho robusto**, particularmente no contexto de máquinas virtuais. A combinação única das tecnologias **KVM e LXC** oferece um equilíbrio harmonioso entre **flexibilidade** e **eficiência**. Isso torna o Proxmox VE uma escolha atraente para organizações que buscam uma solução de virtualização versátil que atenda a uma variedade de cargas de trabalho.

- **XCP-NG:** O XCP-NG se mostra um **desempenho forte** na arena da virtualização. Ele não só oferece desempenho louvável, mas também serve como uma **alternativa econômica** ao Citrix XenServer. Destaca-se em **implantação de pequeno a médio porte**, fornecendo às organizações uma solução open-source e econômica que não compromete o desempenho.

Para resumir, cada plataforma de virtualização se destaca de maneiras diferentes quando se trata de desempenho e escalabilidade, atendendo a diversas necessidades organizacionais e cargas de trabalho.

## Limites atuais do ciclo de vida

Os nomes dos produtos e os modelos de suporte mudaram desde a publicação desta comparação. Considere a tabela de recursos antiga como contexto histórico. Antes de uma decisão de produção, confirme a versão exata, a assinatura, a compatibilidade de hardware e o suporte ao sistema convidado.

| Plataforma | Evidências atuais verificadas | Limite de planejamento |
|---|---|---|
| **VMware ESXi** | As referências VMware existentes descrevem recursos do ESXi e do vSphere | Antes de renovar ou migrar, confirme o nome atual do produto Broadcom, os direitos de uso e a matriz de suporte |
| **XenServer** | A [documentação do XenServer](https://docs.xenserver.com/us/en/xenserver/8/technical-overview/faq.html) identifica o XenServer 8.4 e informa suporte até novembro de 2028 | Consulte a HCL e a lista de convidados compatíveis. O XenServer 8.4 é um fluxo de atualização, não um LTSR do Citrix Virtual Apps and Desktops |
| **Hyper-V** | A [documentação do Microsoft Hyper-V](https://learn.microsoft.com/en-us/windows-server/virtualization/hyper-v/overview?pivots=windows-server) cobre Windows Server 2025, 2022, 2019 e 2016 | Alinhe a versão do host, a licença do Windows Server, o projeto do cluster e os serviços de integração do convidado |
| **Proxmox VE** | [Proxmox VE 9.2](https://www.proxmox.com/en/about/company-details/press-releases/proxmox-virtual-environment-9-2) é a versão atual referenciada aqui | Antes de atualizar, verifique o caminho de atualização, o nível do repositório, o suporte de hardware e a versão do servidor de backup |
| **XCP-ng** | Este artigo mantém o contexto original do XCP-ng e o link oficial do projeto | Antes de mover cargas de trabalho, verifique a versão atual, o suporte do Xen Orchestra e o caminho de conversão |

Estas entradas descrevem o **estado da documentação**, não uma classificação de desempenho. As páginas de lançamento dos fornecedores descrevem os recursos compatíveis. Elas não preveem a taxa de transferência, a latência nem o tempo de recuperação da sua carga de trabalho.
## Limites da migração entre Xen e ESXi

Mover uma VM entre hypervisors é um **projeto de conversão**, não uma cópia de arquivo. A documentação do XenServer descreve a importação e exportação OVF para cargas de trabalho VMware e Hyper-V. O resultado ainda exige revisão dos drivers do convidado, teste de inicialização, rede e aplicação, além de um plano de reversão.

| Aspecto da migração | Verifique antes da mudança |
|---|---|
| **Formato do disco** | Converta os discos virtuais com uma ferramenta verificada e mantenha a origem até o fim da validação |
| **Drivers do convidado** | Remova ferramentas obsoletas e instale as ferramentas do convidado da plataforma de destino |
| **Modo de inicialização** | Alinhe BIOS ou UEFI e confirme a ordem dos discos de inicialização |
| **Identidade de rede** | Prepare um novo endereço MAC ou reserve com cuidado a identidade antiga |
| **Licenciamento** | Verifique novamente os termos de licença do sistema operacional, dos aplicativos e do hardware virtual |
| **Backups** | Restaure uma VM convertida em isolamento antes da mudança para produção |

Os recursos de migração ao vivo variam por plataforma. Armazenamento compartilhado, compatibilidade de CPU, projeto dos switches virtuais e licenças de gerenciamento também afetam os limites. A exportação de uma VM comprova a portabilidade de um pacote. Não comprova a recuperação da aplicação.
## Lista de verificação para decidir sobre virtualização

Registre estes dados antes de escolher uma plataforma:

- **Carga de trabalho:** sistemas operacionais convidados, bancos de dados, dispositivos GPU, contêineres e disponibilidade necessária.
- **Armazenamento:** discos locais, NFS, SMB, iSCSI, Fibre Channel, snapshots e destinos de backup.
- **Operações:** interface de gerenciamento, ferramentas de automação, monitoramento, janela de atualização e experiência dos operadores.
- **Suporte:** versão atual, lista de compatibilidade de hardware, suporte a convidados, licenças e caminho de escalonamento.
- **Recuperação:** método de restauração, tempo esperado, ordem das dependências e reversão testada.

***Escolha a plataforma com o caminho de recuperação testado mais claro para suas cargas de trabalho.***

### **Gerenciamento e Facilidade de Uso**

Gerenciamento eficiente e facilidade de uso desempenham um papel fundamental no universo da virtualização. Veja como cada plataforma facilita a administração de ambientes virtuais:

- **VMware ESXi:** Embora o **VMware ESXi** ofereça **ferramentas abrangentes de gerenciamento**, ele apresenta uma **curva de aprendizado** para iniciantes. No entanto, a VMware resolve esse desafio com o **vCenter Server**, uma solução que **melhora significativamente as capacidades de gerenciamento**. Essa plataforma centralizada simplifica tarefas como provisionamento de VMs, monitoramento e alocação de recursos, tornando-se indispensável para implantações maiores.

- **Citrix XenServer:** O **XenCenter** da Citrix se destaca por sua **interface amigável**, que simplifica muito o processo de configuração e gerenciamento de ambientes virtuais. Administradores, sejam experientes ou novos em virtualização, podem navegar e executar tarefas facilmente, tornando o XenServer uma escolha atraente para quem prioriza facilidade de uso.

- **Hyper-V:** O **Hyper-V** se destaca em **ambientes centrados em Windows**, graças à sua **integração fluida com o Windows Server**. Essa integração simplifica as tarefas de gerenciamento, permitindo que administradores usem ferramentas e fluxos de trabalho familiares. Além disso, a **automação via PowerShell** é um recurso poderoso para administradores, permitindo automatizar tarefas rotineiras e manter a eficiência.

- **Proxmox VE:** O **Proxmox VE** apresenta uma **interface de gerenciamento baseada na web** que se destaca pela **intuitividade** e **acessibilidade**. Essa interface simplifica o gerenciamento tanto de **VMs quanto de contêineres**, oferecendo uma solução unificada para lidar com cargas de trabalho diversas. Seja supervisionando uma única VM ou orquestrando um ambiente conteinerizado, a abordagem amigável do Proxmox VE torna o processo de gerenciamento direto.

- **XCP-NG:** O **XCP-NG** alinha-se à facilidade de uso ao fornecer uma **interface web** semelhante ao XenCenter. Essa interface ajuda administradores a **navegar e configurar ambientes virtuais** com facilidade. Seu design familiar garante uma transição suave para quem já está acostumado com a oferta da Citrix, tornando-o uma escolha sem complicações para gerenciar recursos virtualizados.

Para resumir, cada plataforma de virtualização oferece sua própria abordagem para gerenciamento e facilidade de uso, atendendo a administradores com diferentes níveis de experiência e preferências.

### **Licenciamento e Custos**

Compreender os aspectos financeiros das plataformas de virtualização é essencial para tomar decisões informadas. Aqui está uma análise do licenciamento e custos associados a cada plataforma:

- **VMware ESXi:** As [notas da versão ESXi 8.0 Update 3e](https://techdocs.broadcom.com/us/en/vmware-cis/vsphere/vsphere/8-0/release-notes/esxi-update-and-patch-release-notes/vsphere-esxi-80u3e-release-notes.html) descrevem um **vSphere Hypervisor gratuito** para ambientes fora de produção. A Broadcom não oferece suporte para essa edição. Gerencie cada host com o Host Client. A edição gratuita não se conecta ao vCenter e admite até oito vCPUs por máquina virtual. Se precisar de gerenciamento centralizado, máquinas virtuais maiores ou suporte do fornecedor, confirme a licença paga aplicável e o preço. Recursos avançados e suporte aumentam o custo de grandes implantações.

- **Citrix XenServer:** A Citrix oferece uma abordagem em dois níveis. A **edição de código aberto** do XenServer oferece **recursos básicos sem custo**, tornando-se uma opção atraente para usuários com orçamento limitado. Por outro lado, a Citrix oferece uma **versão paga** que desbloqueia recursos adicionais e acesso a **serviços profissionais de suporte**. As organizações podem escolher a edição que melhor se alinha às suas necessidades e restrições orçamentárias.

- **Hyper-V:** **Hyper-V** é uma escolha econômica para organizações já investidas no ecossistema Microsoft. Ele vem **incluído nas licenças do Windows Server**, eliminando a necessidade de taxas separadas de licenciamento para virtualização. Essa integração simplifica os custos para ambientes centrados em Windows, aumentando a eficiência geral de custos.

- **Proxmox VE:** O Proxmox VE adota um **modelo de código aberto**, sendo **gratuito para todos os usuários**. Essa abordagem está alinhada ao compromisso da plataforma com a virtualização aberta e acessível. No entanto, para empresas que buscam **suporte adicional** e assistência, o Proxmox oferece **assinaturas opcionais de suporte**. Essas assinaturas podem ser valiosas para organizações que desejam orientação profissional mantendo a plataforma principal gratuita.

- **XCP-NG:** O XCP-NG é uma solução de virtualização **totalmente open-source e gratuita**, enfatizando acessibilidade e economia. É uma excelente escolha para organizações que buscam capacidades robustas de virtualização sem o ônus dos custos de licenciamento. A natureza open-source do XCP-NG garante total transparência em termos de despesas.

Para resumir, o licenciamento e os custos associados a essas plataformas de virtualização variam, permitindo que as organizações escolham a opção que melhor se adapta às suas limitações financeiras e requisitos.

## **Casos de Uso**

Determinar a plataforma de virtualização correta depende dos requisitos e objetivos únicos da sua organização. Aqui está uma exploração detalhada dos casos de uso ideais para cada uma dessas soluções de virtualização:

- **VMware ESXi:** Projetado para **grandes empresas**, o VMware ESXi se destaca em cenários que exigem **desempenho de alto nível**, um conjunto rico de **recursos avançados** e capacidade financeira para licenciamento. É a escolha preferida para organizações com necessidades extensas de recursos, demandas de alta disponibilidade e ambientes complexos de virtualização.

- **Citrix XenServer:** O XenServer da Citrix se sobressai quando as organizações priorizam **soluções de Infraestrutura de Desktop Virtual (VDI)**. Sua força está na **simplicidade de uso** e nas **ferramentas eficientes de gerenciamento**. Se seu foco é fornecer serviços de desktop remoto ou suportar muitos desktops virtuais, o XenServer é uma escolha estratégica.

- **Hyper-V:** O Hyper-V da Microsoft é o claro vencedor para empresas profundamente integradas ao **ecossistema tecnológico Microsoft**. Ele oferece uma solução de virtualização econômica, pois vem incluído nas **licenças do Windows Server**. Isso o torna particularmente atraente para organizações que dependem fortemente dos produtos e serviços Microsoft.

- **Proxmox VE:** O Proxmox VE surge como uma solução versátil, atendendo a ambientes que requerem tanto **máquinas virtuais (VMs) quanto containers**. Seu destaque é a **interface amigável**, tornando-o acessível para administradores com diferentes níveis de expertise. O Proxmox VE é adequado para organizações que buscam flexibilidade e eficiência na gestão de cargas de trabalho diversas.

- **XCP-NG:** O XCP-NG representa uma escolha atraente para quem busca uma **alternativa open-source** com desempenho respeitável. Sua **compatibilidade com cargas de trabalho XenServer** assegura uma transição suave para organizações que desejam migrar sem ficar presas a um fornecedor. O XCP-NG é adequado para implantações de pequeno a médio porte que priorizam tanto custo-benefício quanto funcionalidade.

Em essência, a escolha de uma plataforma de virtualização deve estar alinhada de perto com as necessidades específicas da sua organização, seja em desempenho, simplicidade, considerações orçamentárias ou flexibilidade.

## Lista de seleção de plataforma para 2026

Comece pelo suporte e pelo licenciamento, não pela contagem de recursos. Antes da implantação, confirme o caminho de versões atual, a lista de compatibilidade de hardware, a integração de backups, o acesso de gerenciamento e o plano de saída.

Use estas perguntas para montar uma lista curta:

- Você precisa de integração com convidados Windows, flexibilidade Linux ou ambos?
- A plataforma oferece suporte à sua CPU, controladora de armazenamento, adaptador de rede e dispositivos de passthrough?
- Como você aplicará patches aos hosts sem perder acesso ao gerenciamento?
- Como restaurará um convidado em outro hardware?
- O que ocorre quando uma assinatura, licença ou contrato de suporte do fornecedor termina?

O Proxmox VE publica guias de administração para a versão atual. A Microsoft mantém a [documentação do Hyper-V](https://learn.microsoft.com/en-us/virtualization/hyper-v-on-windows/). Consulte a documentação VMware no portal atual de suporte Broadcom, pois nomes de produtos, acesso a downloads e caminhos de licenciamento mudaram após a aquisição. Trate tabelas antigas de benchmark como históricas, a menos que indiquem hardware, convidado, armazenamento e carga de trabalho.

## **Conclusão**

No cenário da virtualização, onde competem **VMware ESXi**, **Citrix XenServer**, **Hyper-V**, **Proxmox VE** e **XCP-NG**, não existe um campeão universal. Cada plataforma traz seus pontos fortes e limitações, tornando a escolha profundamente dependente das demandas específicas.

Para chegar à seleção ideal, é imprescindível realizar uma análise abrangente dos pré-requisitos da sua organização. Considere fatores como **expectativas de desempenho**, **restrições orçamentárias**, **integração com tecnologias existentes** e **interfaces de gerenciamento preferidas**. Só por meio dessa avaliação cuidadosa você poderá identificar a solução de virtualização que melhor se alinha às suas aspirações e necessidades operacionais.

Lembre-se, o cenário da virtualização é dinâmico, e o que serve para uma organização pode não servir para outra. Não é apenas uma disputa entre plataformas, mas um alinhamento estratégico da tecnologia com seus objetivos e circunstâncias distintas. Escolha com sabedoria, e sua jornada na virtualização será uma base sólida para seus esforços de TI.

Para documentação detalhada e downloads dessas plataformas de virtualização, visite seus respectivos sites:

- [VMware ESXi](https://www.vmware.com/products/esxi.html)
- [Citrix XenServer](https://www.citrix.com/en-in/products/citrix-hypervisor/)
- [Hyper-V](https://learn.microsoft.com/en-us/windows-server/virtualization/hyper-v/hyper-v-technology-overview)
- [Proxmox VE](https://www.proxmox.com/proxmox-ve)
- [XCP-NG](https://xcp-ng.org/)

## Referências

- [Documentação VMware ESXi](https://docs.vmware.com/en/VMware-vSphere/index.html)
- [Documentação Citrix XenServer](https://docs.citrix.com/en-us/citrix-hypervisor.html)
- [Documentação Microsoft Hyper-V](https://docs.microsoft.com/en-us/virtualization/hyper-v-on-windows/)
- [Documentação Proxmox VE](https://pve.proxmox.com/wiki/Main_Page)
- [Documentação XCP-NG](https://xcp-ng.org/docs/)
