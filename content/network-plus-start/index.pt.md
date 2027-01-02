---
title: "Curso CompTIA Network+ N10-009 com laboratórios de diagnóstico e solução de problemas"
date: 2023-07-28
toc: true
draft: false
description: "Pratique a solução de falhas do N10-009 com laboratórios progressivos, uma prova final com três falhas, transcrições e um exercício de retorno IPv6."
lastmod: 2027-01-02
genre: ["CompTIA Network+", "N10-009", "Redes", "Curso de Certificação"]
tags: ["CompTIA Network+", "N10-009", "laboratório de redes", "conceitos de redes", "implementação de redes", "operações de rede", "segurança de redes", "solução de problemas de rede", "preparação para o exame"]
course_landing: true
course_keywords: ["solução de problemas de rede"]
cover: "/img/cover/A_cartoon_illustration_of_a_person_holding_a_Network.webp"
coverAlt: "Ilustração de desenho de uma pessoa segurando um selo de certificação Network+, cercada por dispositivos de rede e cabos, representando o Curso de Domínio Network+."
coverCaption: "Impulsione sua carreira em redes"
---

**O exame N10-009 tem cinco domínios.** Use os objetivos oficiais para conferir cada tópico antes de agendar seu exame. Este curso é um guia de estudo e não substitui a prática de configuração supervisionada.

| Domínio | Peso | Foco de estudo |
|---|---:|---|
| **Conceitos de Redes** | 23% | Protocolos, endereçamento, portas e arquitetura |
| **Implementação de Redes** | 20% | Roteamento, comutação, redes sem fio e instalação física |
| **Operações de Rede** | 19% | Monitoramento, documentação, serviços e recuperação |
| **Segurança de Redes** | 14% | Acesso, segmentação, fortalecimento e ameaças |
| **Solução de Problemas de Rede** | 24% | Método, isolamento de falhas, ferramentas e evidências |

## Recursos

Consulte o documento [N10-009, versão 6.0 (PDF)](https://lecbyo.files.cmp.optimizely.com/download/35a7403ab73211ef9dcda6f347fbf652) para ver os nomes atuais dos tópicos. O link da AzureEdge abaixo leva à versão 4.0.

- [Dicas para passar nos exames CompTIA](/articles/tips-and-tricks-for-passing-comptia-exams/)
- [Teste de prática Network+](/network-plus-practice-test/)
- [Objetivos oficiais do exame Network+ N10-009](https://comptiacdn.azureedge.net/webcontent/docs/default-source/exam-objectives/comptia-network-n10-009-exam-objectives-%284-0%29-%281%29.pdf?sfvrsn=f31cc6c4_4)
- [Vídeos Network Plus do Professor Messer](https://www.youtube.com/watch?v=As6g6IXcVa4&list=PLG49S3nxzAnlCJiCrOYuRYb6cne864a7G/)
- [Recursos adicionais de aprendizagem (em inglês)](https://simeononsecurity.com/recommendations/learning_resources/)

## Domínio 1: Conceitos de Redes (23%)

{{< figure src="networking-fundamentals-osi-model.webp" alt="Um gráfico informativo que mostra nós de rede interconectados e ilustra as camadas do modelo OSI e suas funções. Cada camada tem código de cor e rótulo, formando um guia visual para entender as camadas e suas interações." caption="Navegando pelas camadas de rede: um guia visual dos fundamentos do modelo OSI." >}}

### [rastreamento de pacotes OSI e redes virtuais](/network-plus/networking-fundamentals-osi-model-topologies-network-types/) {#introdução-aos-fundamentos-de-redes}

- Introdução à importância dos fundamentos de redes
- Visão geral do modelo OSI e dos conceitos de encapsulamento
- Exploração das topologias de rede e suas características
- Explicação detalhada das sete camadas do modelo OSI
- Funções, protocolos e exemplos associados a cada camada
- Ênfase no papel do encapsulamento na transmissão de dados
- Exploração de várias topologias de rede: barramento, estrela, anel, malha e híbrida
- Vantagens, desvantagens e casos de uso de cada topologia
- Discussão do impacto da topologia no desempenho e na tolerância a falhas da rede
- Comparação entre LAN, WAN, MAN, PAN e WLAN
- Entendimento do escopo e dos casos de uso típicos de cada tipo de rede
- Diferenciação entre redes cliente-servidor e ponto a ponto
- Rastrear ICMP e HTTP por um roteador, verificar a recuperação do enlace e comparar projetos de redes modernas

[Identifique uma VLAN incorreta no comutador virtual](/network-plus/networking-fundamentals-osi-model-topologies-network-types/#find-virtual-switch-vlan-mismatch)

[Verifique o que um túnel GRE protege (objetivos 1.4 e 1.8)](/network-plus/networking-fundamentals-osi-model-topologies-network-types/#verify-gre-forwarding-and-ipsec-protection)

### [Cabos, conectores e endereçamento IP (em inglês)](https://simeononsecurity.com/network-plus/cables-connectors-ip-addressing-guide/) {#cabos-conectores-e-endereçamento-ip}

- Visão geral dos diferentes tipos de cabo e do uso adequado de cada um
- Explicação de conectores, padrões de terminação e tipos de fibra
- Configuração de sub-redes e entendimento dos esquemas de endereçamento IP

### [Portas, protocolos e serviços de rede (em inglês)](https://simeononsecurity.com/network-plus/mastering-network-ports-protocols-guide-secure-communication-networking/) {#portas-protocolos-e-serviços-de-rede}

- Explicação das portas e protocolos comuns e suas aplicações
- Apresentação de alternativas criptografadas para comunicação segura
- Entendimento dos tipos de protocolo IP e da diferença entre orientado a conexão e sem conexão

### [Serviços de rede, DHCP, DNS e hora segura](/network-plus/network-services-connectivity-options-architecture/) {#serviços-de-rede-opções-de-conectividade-e-arquitetura}

- Exploração dos serviços DHCP, DNS e NTP e de suas funcionalidades
- [Comparar os registros do cliente, do retransmissor e do servidor após uma falha de concessão DHCP](/network-plus/network-services-connectivity-options-architecture/#locate-failed-dhcp-lease)
- [Verifique a atualidade, o desvio e a autenticação de uma amostra de tempo](/network-plus/network-services-connectivity-options-architecture/#verify-authenticated-time-source)
- [Verifique DNSSEC em uma conexão criptografada](/network-plus/network-services-connectivity-options-architecture/#check-dnssec-over-encrypted-dns)
- [Diagnostique uma resposta DNS negativa em cache](/network-plus/network-services-connectivity-options-architecture/#diagnose-cached-negative-dns-answer)
- Entendimento da arquitetura básica de redes corporativas e de datacenter
- Resumo dos conceitos de nuvem e das opções de conectividade
- Explicação dos diferentes tipos de conexão em redes de armazenamento
- Discussão das tecnologias Fibre Channel, FCoE e iSCSI

### [Computação em nuvem e conceitos de infraestrutura (em inglês)](https://simeononsecurity.com/network-plus/cloud-computing-infrastructure-concepts/) {#computação-em-nuvem-e-conceitos-de-infraestrutura}

- Entendimento dos modelos de implantação: público, privado, híbrido e comunitário
- Explicação dos modelos de serviço: SaaS, IaaS, PaaS e DaaS
- Introdução à infraestrutura como código e sua importância na automação
- Exploração das implicações de segurança na computação em nuvem e na multilocação
- Entendimento dos conceitos de elasticidade e escalabilidade em redes
- Destaque da importância das medidas de segurança de rede


## Domínio 2: Implementação de Redes (20%)

{{< figure src="network-devices-management.webp" alt="Imagem que mostra um técnico de rede gerenciando um painel de controle com vários dispositivos de rede, como roteadores, switches e pontos de acesso. O técnico conecta cabos, configura ajustes e otimiza o desempenho da rede. Os dispositivos têm rótulos e códigos de cor para maior clareza." caption="Dominando a rede: gestão eficiente de dispositivos de rede." >}}

### [Introdução aos dispositivos de rede (em inglês)](https://simeononsecurity.com/network-plus/introduction-to-networking-devices-roles-features-comparison/) {#introdução-aos-dispositivos-de-rede}

- Visão geral dos dispositivos de rede e de seus papéis
- Explicação de switches de camada 2, roteadores, hubs, pontos de acesso e outros
- Comparação de vários dispositivos de rede e de suas características

### [Tecnologias e conceitos de roteamento](/network-plus/routing-technologies-concepts/) {#tecnologias-e-conceitos-de-roteamento}

- [Verifique o atraso na fila de saída](/network-plus/routing-technologies-concepts/#verify-egress-queue-delay)

- Entendimento dos protocolos de roteamento dinâmico: RIP, OSPF, EIGRP, BGP
- Explicação dos protocolos de roteamento de estado de enlace, vetor de distância e híbridos
- Configuração e uso de roteamento estático e rotas padrão

### [Filas QoS, modelagem e policiamento de tráfego (em inglês)](https://simeononsecurity.com/network-plus/bandwidth-management-qos-networkplus-certification-exam-guide/) {#gerenciamento-de-largura-de-banda-e-qos}

- [Calcule o acúmulo na fila durante uma rajada e escolha como limitar a taxa (em inglês)](https://simeononsecurity.com/network-plus/bandwidth-management-qos-networkplus-certification-exam-guide/#shape-or-police-a-traffic-burst)

- Introdução ao gerenciamento de largura de banda e à modelagem de tráfego
- Explicação dos princípios e técnicas de qualidade de serviço (QoS)
- Implementação de QoS para priorizar o tráfego de rede

### [Recursos e configurações de comutação Ethernet (em inglês)](https://simeononsecurity.com/network-plus/ethernet-switching-vlans-port-configurations-security/) {#recursos-e-configurações-de-comutação-ethernet}

- Configuração e implantação de VLANs e VLANs de voz
- Explicação das configurações de porta, marcação e agregação
- Implementação de segurança de porta, espelhamento e jumbo frames

### [Associações ARP e verificação de conflitos IPv6](/network-plus/address-resolution-protocol-arp-neighbor-discovery-protocol-ndp/) {#protocolo-de-resolução-de-endereços-arp-e-protocolo-de-descoberta-de-vizinhos}

- Entendimento do ARP e de seu papel na resolução de endereços IP em endereços MAC
- Explicação do Protocolo de Descoberta de Vizinhos (NDP) em redes IPv6
- Solução de problemas comuns relacionados ao ARP e ao NDP

[Compare evidências ARP para DHCP e endereços estáticos](/network-plus/address-resolution-protocol-arp-neighbor-discovery-protocol-ndp/#compare-dai-binding-evidence)

[Verifique a recuperação após um conflito de endereços IPv6](/network-plus/address-resolution-protocol-arp-neighbor-discovery-protocol-ndp/#verify-ipv6-address-conflict)

### [Padrões e tecnologias sem fio](/network-plus/network-plus-course-wireless-standards-technologies/) {#padrões-e-tecnologias-sem-fio}

- Exploração dos diferentes padrões 802.11: a, b, g, n, ac, ax
- Frequências, alcance e agregação de canais em redes sem fio
- Visão geral dos tipos de antena, padrões de criptografia e configurações de SSID

### [Tecnologias celulares e comunicação sem fio (em inglês)](https://simeononsecurity.com/network-plus/network-plus-course-cellular-technologies-wireless-communication/) {#tecnologias-celulares-e-comunicação-sem-fio}

- Entendimento das tecnologias celulares: CDMA, GSM, LTE, 3G, 4G, 5G
- Exploração dos conceitos de MIMO e MU-MIMO na comunicação sem fio
- Análise dos avanços e das implicações das redes celulares


## Domínio 3: Operações de Rede (19%)

{{< figure src="network-performance-monitoring.webp" alt="Imagem que mostra um centro de operações de rede (NOC) com várias telas exibindo métricas de desempenho em tempo real, registros e dados de sensores ambientais. Técnicos monitoram e gerenciam o desempenho da rede e tratam de quaisquer problemas. O NOC é bem organizado e equipado com ferramentas avançadas de monitoramento." caption="Otimizando o desempenho da rede: dentro do centro de operações de rede (NOC)." >}}

### [Monitoramento e gerenciamento de desempenho (em inglês)](https://simeononsecurity.com/network-plus/network-plus-course-performance-monitoring-management/) {#monitoramento-e-gerenciamento-de-desempenho}
- Introdução às métricas e aos sensores de desempenho
- Entendimento das métricas de desempenho de dispositivo e chassis
- Monitoramento de temperatura, uso de CPU e memória
- Métricas de rede: largura de banda, latência e jitter
- Visão geral do SNMP (Protocolo Simples de Gerenciamento de Rede)
- Uso de traps, OIDs e MIBs para monitoramento

### [Registro de eventos da rede (em inglês)](https://simeononsecurity.com/network-plus/network-plus-course-understanding-importance-network-logs-logging/) {#registros-e-registro-de-logs-de-rede}
- Importância dos registros de dispositivos de rede
- Revisões de logs e sua importância
- Tipos de log: logs de tráfego, logs de auditoria, syslog
- Níveis de registro e níveis de gravidade
- Estatísticas e status de interface e sua interpretação
- Monitoramento de erros ou alertas de interface

### [Fatores ambientais e sensores (em inglês)](https://simeononsecurity.com/network-plus/environmental-factors-sensors-network-monitoring/) {#fatores-ambientais-e-sensores}
- Monitoramento de fatores ambientais: temperatura, umidade, energia elétrica
- Importância do monitoramento de inundações e de seu impacto na rede
- Linhas de base e sua importância no monitoramento de rede
- Visão geral dos dados de NetFlow para análise de rede
- Acompanhamento do tempo de atividade e de inatividade da rede

### [Planos, procedimentos e políticas (em inglês)](https://simeononsecurity.com/network-plus/network-plus-course-plans-procedures-policies/) {#planos-procedimentos-e-políticas}
- Introdução a planos e procedimentos nas operações de rede
- Gerenciamento de mudanças e seu papel na manutenção da estabilidade da rede
- Plano de resposta a incidentes, plano de recuperação de desastres e plano de continuidade de negócios
- Ciclo de vida do sistema e seu impacto nas operações de rede
- Procedimentos operacionais padrão (SOPs) para gerenciamento de rede

### [Documentação e políticas (em inglês)](https://simeononsecurity.com/network-plus/network-plus-course-documentation-policies-network-management/) {#documentação-e-políticas}
- Importância dos documentos e das políticas organizacionais
- Visão geral da documentação comum: diagramas de rede, diagramas de cabeamento
- Relatórios de levantamento de local e relatórios de auditoria e avaliação
- Configurações de linha de base e seu papel no gerenciamento de rede
- Entendimento dos acordos comuns: NDA, SLA, MOU

### [Disponibilidade e resiliência da rede (em inglês)](https://simeononsecurity.com/network-plus/network-availability-resilience-enhancement/) {#disponibilidade-e-resiliência-da-rede}
- Explicação dos conceitos de alta disponibilidade (HA) e recuperação de desastres (DR)
- Balanceamento de carga e seu papel para garantir a disponibilidade da rede
- Multipath e agregação de NICs para redundância
- Hardware redundante e clustering para maior resiliência da rede
- Suporte de instalações e infraestrutura para o tempo de atividade da rede

### [Backup e restauração (em inglês)](https://simeononsecurity.com/network-plus/network-plus-course-backup-restore-network-stability-resilience/) {#backup-e-restauração}
- Importância do backup e da restauração de dispositivos de rede
- Backup e restauração do estado e da configuração do dispositivo
- Entendimento dos diferentes sites de recuperação: frio, morno, quente e em nuvem
- Implementação de mecanismos de redundância e alta disponibilidade (HA)
- MTTR, MTBF, RTO e RPO nas operações de rede

## Domínio 4: Segurança de Redes (14%)

{{< figure src="network-security-administration.webp" alt="Imagem que ilustra um administrador de rede configurando um firewall de rede, implementando listas de controle de acesso (ACLs) e gerenciando atualizações de patch e firmware em dispositivos de rede. O administrador trabalha com diligência para reforçar a segurança da rede e proteger contra vulnerabilidades." caption="Reforçando a segurança da rede: a vigilância do administrador em ação." >}}

### [Técnicas de fortalecimento de rede (em inglês)](https://simeononsecurity.com/network-plus/network-plus-course-network-hardening-techniques/) {#técnicas-de-fortalecimento-de-rede}
- Introdução ao fortalecimento de rede
- Boas práticas para fortalecimento de rede
- Proteção do SNMP (Protocolo Simples de Gerenciamento de Rede)
- Implementação do Router Advertisement (RA) Guard
- Configuração de segurança de porta e inspeção dinâmica de ARP
- Policiamento do plano de controle e VLANs privadas

### [Segurança física e sua importância (em inglês)](https://simeononsecurity.com/network-plus/network-plus-course-importance-of-physical-security/) {#segurança-física-e-sua-importância}
- Entendimento da importância da segurança física
- Implementação de boas práticas de segurança física
- Proteção das portas de switch e desativação de serviços desnecessários
- Alteração de senhas padrão e imposição de complexidade de senha
- Implementação de DHCP snooping e alteração da VLAN padrão

### [Atualizações de firmware e aplicação de correções (em inglês)](https://simeononsecurity.com/network-plus/network-plus-course-firmware-and-patch-management/) {#gerenciamento-de-patches-e-firmware}
- Importância do gerenciamento de patches e firmware na segurança de rede
- Boas práticas para gerenciar patches e atualizações de firmware
- Configuração de listas de controle de acesso e acesso baseado em função
- Entendimento das regras de firewall e da negação implícita e explícita
- Considerações e boas práticas de segurança sem fio

### [Segurança sem fio e acesso de IoT](/network-plus/network-plus-course-wireless-security-iot-access/) {#segurança-sem-fio-e-acesso-de-iot}
- Implementação de filtragem MAC e posicionamento adequado de antenas
- Definição de níveis de potência adequados para redes sem fio
- Configuração de isolamento de cliente sem fio e isolamento de rede de convidados
- Entendimento de chaves pré-compartilhadas (PSK) e EAP (Protocolo de Autenticação Extensível)
- Exploração de geofencing e portal cativo para maior segurança sem fio
- Considerações sobre acesso de IoT e proteção de dispositivos IoT

### [Métodos de detecção e prevenção (em inglês)](https://simeononsecurity.com/network-plus/network-plus-course-detection-prevention-methods/) {#métodos-de-detecção-e-prevenção}
- Exploração de vários métodos de detecção para segurança de rede
- Implementação de detecção por câmera e detecção de movimento
- Uso de etiquetas de ativos e mecanismos de detecção de violação
- Treinamento de funcionários e seu papel na prevenção
- Implementação de hardware de controle de acesso, como leitores de crachá e biometria
- Importância de trancar racks, armários e antecâmaras de controle de acesso

### [Descarte e sanitização de ativos (em inglês)](https://simeononsecurity.com/network-plus/network-plus-course-asset-disposal-sanitization-network-security/) {#descarte-e-sanitização-de-ativos}
- Boas práticas para descarte de ativos na segurança de rede
- Execução de redefinição de fábrica e apagamento de configurações
- Sanitização de dispositivos antes do descarte para garantir a segurança dos dados
- Métodos adequados para descartar ativos de rede com segurança


## Domínio 5: Solução de Problemas de Rede (24%)

{{< figure src="network-troubleshooting-technician.webp" alt="Imagem que mostra um técnico de rede usando ferramentas de diagnóstico, como um testador de cabo e um notebook com ferramentas de software de rede, para solucionar e resolver problemas de conectividade da rede. O técnico está cercado por um rack de rede e cabos." caption="Solução de problemas de rede em ação: técnico resolvendo problemas de conectividade." >}}

### [Metodologia de solução de problemas de rede](/network-plus/network-troubleshooting-methodology/) {#metodologia-de-solução-de-problemas-de-rede}

- Introdução à solução de problemas de rede
- Identifique o problema: coletar informações, questionar usuários e determinar sintomas
- Estabeleça uma teoria da causa provável: considerar várias abordagens e usar o modelo OSI
- Teste a teoria para determinar a causa: confirmar ou reestabelecer teorias
- Estabeleça um plano de ação: resolver o problema e identificar possíveis efeitos
- Implemente a solução ou escale: corrigir o problema ou escalar conforme necessário
- Verifique a funcionalidade completa do sistema: garantir que o problema foi resolvido e implementar medidas preventivas
- Documente descobertas, ações, resultados e lições aprendidas. Confirme que o usuário concluiu a tarefa original antes de fechar o chamado.
- [Planeje um reparo com reversão clara](/network-plus/network-troubleshooting-methodology/#plan-a-scoped-repair)

### [Solução de problemas de conectividade de cabos (em inglês)](https://simeononsecurity.com/network-plus/network-plus-course-troubleshooting-cable-connectivity-issues/) {#solução-de-problemas-de-conectividade-de-cabos}
- Considerações comuns sobre cabos: taxa de transferência, velocidade e distância
- Entendimento de cabos blindados e não blindados, cabos plenum e cabos para riser
- Exploração de aplicações de cabo: cabos rollover e de console, cabos crossover e Power over Ethernet
- Solução de problemas comuns de cabo: atenuação, interferência, pinagem incorreta, portas defeituosas, aberto e curto e outros
- Ferramentas essenciais para solução de problemas de cabo: alicate de crimpagem, punchdown tool, gerador de tom, testador de cabo e outras

### [Ferramentas de rede, recuperação do dispositivo de saída e vizinhos](/network-plus/network-plus-course-network-software-tools-commands/) {#ferramentas-e-comandos-de-software-de-rede}
- Exploração de ferramentas essenciais de software de rede: analisador de WiFi, analisador de protocolo, testador de velocidade de largura de banda e outros
- Entendimento das ferramentas de linha de comando: ping, ipconfig/ifconfig/ip, nslookup/dig, traceroute/tracert e outras
- Comandos básicos de plataforma de rede para solução de problemas: `show interface`, `show config`, `show route` e outros. Verifique a sintaxe do sistema operacional do dispositivo antes de executar o comando.
- Considerações ao usar ferramentas e comandos de software de rede: revisão da configuração do dispositivo, tabelas de roteamento e outros
[Verifique qual switch está conectado ao uplink](/network-plus/network-plus-course-network-software-tools-commands/#verify-uplink-neighbor)

### [Solução de problemas gerais de rede (em inglês)](https://simeononsecurity.com/network-plus/network-plus-course-troubleshooting-general-networking-issues/) {#solução-de-problemas-gerais-de-rede}
- Problemas comuns de rede: colisões, tempestades de broadcast, endereços MAC e IP duplicados, roteamento assimétrico e outros
- Técnicas de solução de problemas para casos específicos: loops de comutação, loops de roteamento, problemas de servidor DHCP e outros
- Considerações sobre desempenho de rede e linhas de base
- Tratamento de problemas relacionados à segurança: configurações de firewall, serviços, portas e endereços bloqueados e outros
- Exploração de desafios de DNS, NTP, BYOD e recursos licenciados

## Laboratório Progressivo N10-009

Use o **Cisco Packet Tracer**, a versão estável mais recente que não seja beta, oferecida pela Cisco Networking Academy. A linha de base usa apenas dispositivos integrados do Packet Tracer. Não é necessário baixar imagem IOS. Mantenha o projeto isolado de redes de produção.

**Pré-requisitos:** Um computador compatível com a versão atual do Packet Tracer, uma conta gratuita da Cisco Networking Academy e permissão para instalar software e salvar arquivos de projeto.

**Tempo:** Planeje de 20 a 30 horas para os 29 checkpoints e 3 horas para o exame final prático.

### Topologia

```text
Nuvem da Internet
     |
    R2
     |
    R1
     |
    SW1 ===== SW2 ---- SRV1
     |         | \
   PC-A      PC-B AP1 )) LAP1
                   AP2 )) IOT1
```

- **R1** roteia as VLANs do campus e se conecta ao R2 por `10.255.0.0/30`.
- **R2** representa a borda da WAN. Sua interface loopback `198.51.100.1/32` representa um destino externo de teste.
- **SW1** e **SW2** usam dois links para trabalho posterior com VLAN, spanning tree e agregação.
- **AP1** atende o SSID da equipe na VLAN 10. **AP2** atende o SSID de IoT na VLAN 40.
- **PC-A**, **PC-B**, **LAP1** e **IOT1** fornecem endpoints de teste.
- **SRV1** se conecta ao SW2 na VLAN 30 em `10.10.30.10/24`. Ele fornece os serviços compatíveis do Packet Tracer conforme as lições os adicionam.

### Plano de endereçamento

| Segmento | Prefixo IPv4 | Prefixo de documentação IPv6 | Gateway |
|---|---|---|---|
| **VLAN 10 Usuários** | `10.10.10.0/24` | `2001:db8:10::/64` | `.1` e `::1` |
| **VLAN 20 Voz** | `10.10.20.0/24` | `2001:db8:20::/64` | `.1` e `::1` |
| **VLAN 30 Servidores** | `10.10.30.0/24` | `2001:db8:30::/64` | `.1` e `::1` |
| **VLAN 40 IoT** | `10.10.40.0/24` | `2001:db8:40::/64` | `.1` e `::1` |
| **VLAN 99 Gerenciamento** | `10.10.99.0/24` | `2001:db8:99::/64` | `.1` e `::1` |
| **R1 para R2** | `10.255.0.0/30` | `2001:db8:255::/64` | R1 `.1`, R2 `.2` |

O bloco `2001:db8::/32` é reservado para documentação. O laboratório o usa para evitar colisões com atribuições IPv6 reais.

A configuração inicial verifica a conectividade IPv4 até R2. Configure o endereço IPv6 de trânsito reservado para R2 no [exercício de rota de retorno IPv6 (em inglês)](https://simeononsecurity.com/network-plus/network-plus-course-troubleshooting-general-networking-issues/#verify-an-ipv6-return-path-objectives-21-and-53) opcional, em uma cópia separada do projeto.

### Obtenha o Packet Tracer legalmente

1. Crie ou use uma conta da Cisco Networking Academy.
2. Inscreva-se no curso gratuito da Cisco [Curso introdutório de Cisco Packet Tracer](https://www.netacad.com/courses/getting-started-cisco-packet-tracer/1000).
3. Baixe o instalador estável mais recente que não seja beta a partir do curso. Não use espelho, instalador compartilhado ou imagem IOS de terceiros.
4. Instale o pacote para o seu sistema operacional, aceite a licença da Cisco e faça login.
5. Abra **Help > About**. Registre a versão em `00-environment.md`.

### Inventário de dispositivos

Adicione estes dispositivos integrados:

| Nome no laboratório | Dispositivo do Packet Tracer | Quantidade |
|---|---|---:|
| **R1, R2** | Roteador 2911 | 2 |
| **SW1, SW2** | Switch 2960 | 2 |
| **SRV1** | Server-PT | 1 |
| **PC-A, PC-B** | PC-PT | 2 |
| **LAP1** | Laptop-PT | 1 |
| **AP1, AP2** | AccessPoint-PT | 2 |
| **IOT1** | Qualquer dispositivo final IoT sem fio | 1 |

### Mapa exato de portas

| Porta do dispositivo | Porta conectada | Função |
|---|---|---|
| **R1 G0/0** | R2 G0/0 | Trânsito roteado |
| **R1 G0/1** | SW1 G0/1 | Trunk de campus 802.1Q |
| **SW1 G0/2** | SW2 G0/1 | Trunk de switch 802.1Q |
| **SW1 F0/1** | PC-A F0 | Acesso à VLAN 10 |
| **SW2 F0/1** | SRV1 F0 | Acesso à VLAN 30 |
| **SW2 F0/2** | PC-B F0 | Acesso à VLAN 10 |
| **SW2 F0/3** | AP1 Port 0 | Acesso da equipe à VLAN 10 |
| **SW2 F0/4** | AP2 Port 0 | Acesso de IoT à VLAN 40 |
| **LAP1 Wireless0** | Rádio do AP1 | Sem fio da equipe |
| **IOT1 wireless** | Rádio do AP2 | Sem fio de IoT |

Use links de cobre diretos para todas as conexões com fio. O Packet Tracer trata o crossover dependente do meio Ethernet nesses modelos de dispositivo.

### Configuração base do roteador

Insira esta configuração no R1:

```console
enable
configure terminal
hostname R1
no ip domain-lookup
ipv6 unicast-routing
interface g0/0
 description Transit_to_R2
 ip address 10.255.0.1 255.255.255.252
 ipv6 address 2001:db8:255::1/64
 no shutdown
interface g0/1
 no shutdown
interface g0/1.10
 encapsulation dot1Q 10
 ip address 10.10.10.1 255.255.255.0
 ipv6 address 2001:db8:10::1/64
interface g0/1.20
 encapsulation dot1Q 20
 ip address 10.10.20.1 255.255.255.0
 ipv6 address 2001:db8:20::1/64
interface g0/1.30
 encapsulation dot1Q 30
 ip address 10.10.30.1 255.255.255.0
 ipv6 address 2001:db8:30::1/64
interface g0/1.40
 encapsulation dot1Q 40
 ip address 10.10.40.1 255.255.255.0
 ipv6 address 2001:db8:40::1/64
interface g0/1.99
 encapsulation dot1Q 99
 ip address 10.10.99.1 255.255.255.0
 ipv6 address 2001:db8:99::1/64
ip route 0.0.0.0 0.0.0.0 10.255.0.2
end
copy running-config startup-config
```

Insira esta configuração no R2:

```console
enable
configure terminal
hostname R2
no ip domain-lookup
interface g0/0
 description Transit_to_R1
 ip address 10.255.0.2 255.255.255.252
 no shutdown
interface loopback0
 ip address 198.51.100.1 255.255.255.255
ip route 10.10.0.0 255.255.0.0 10.255.0.1
end
copy running-config startup-config
```

### Configuração inicial do comutador {#configuração-base-do-switch}

Insira este bloco compartilhado nos dois switches:

```console
enable
configure terminal
vlan 10
 name USERS
vlan 20
 name VOICE
vlan 30
 name SERVERS
vlan 40
 name IOT
vlan 99
 name MANAGEMENT
end
```

No SW1, insira:

```console
configure terminal
hostname SW1
interface g0/1
 description Trunk_to_R1
 switchport mode trunk
 switchport trunk allowed vlan 10,20,30,40,99
interface g0/2
 description Trunk_to_SW2
 switchport mode trunk
 switchport trunk allowed vlan 10,20,30,40,99
interface f0/1
 description PC-A
 switchport mode access
 switchport access vlan 10
 spanning-tree portfast
interface vlan 99
 ip address 10.10.99.11 255.255.255.0
 no shutdown
ip default-gateway 10.10.99.1
end
copy running-config startup-config
```

No SW2, insira:

```console
configure terminal
hostname SW2
interface g0/1
 description Trunk_to_SW1
 switchport mode trunk
 switchport trunk allowed vlan 10,20,30,40,99
interface f0/1
 description SRV1
 switchport mode access
 switchport access vlan 30
 spanning-tree portfast
interface f0/2
 description PC-B
 switchport mode access
 switchport access vlan 10
 spanning-tree portfast
interface f0/3
 description AP1_STAFF
 switchport mode access
 switchport access vlan 10
 spanning-tree portfast
interface f0/4
 description AP2_IOT
 switchport mode access
 switchport access vlan 40
 spanning-tree portfast
interface vlan 99
 ip address 10.10.99.12 255.255.255.0
 no shutdown
ip default-gateway 10.10.99.1
end
copy running-config startup-config
```

### Configuração dos endpoints

Use **Desktop > IP Configuration** em cada endpoint:

| Endpoint | Endereço IPv4 | Máscara | Gateway | DNS |
|---|---|---|---|---|
| **PC-A** | `10.10.10.10` | `255.255.255.0` | `10.10.10.1` | `10.10.30.10` |
| **PC-B** | `10.10.10.20` | `255.255.255.0` | `10.10.10.1` | `10.10.30.10` |
| **SRV1** | `10.10.30.10` | `255.255.255.0` | `10.10.30.1` | `10.10.30.10` |

Abra a aba **Config** de cada ponto de acesso. Defina o SSID `LAB-STAFF` para o AP1 e o SSID `LAB-IOT` para o AP2. Selecione WPA2-PSK quando estiver disponível. Crie uma chave exclusiva do laboratório e mantenha-a fora das capturas de tela enviadas. Conecte o LAP1 ao AP1 e o IOT1 ao AP2. Atribua `10.10.10.30/24` ao LAP1 e `10.10.40.30/24` ao IOT1, com os gateways de suas VLANs.

### Verificação da linha de base

Execute:

```console
R1# show ip interface brief
R1# show ip route
SW1# show vlan brief
SW1# show interfaces trunk
SW2# show mac address-table dynamic
PC-A> ping 10.10.10.1
PC-A> ping 10.10.30.10
PC-A> tracert 198.51.100.1
```

Fatos esperados:

- R1 G0/0 e G0/1 mostram `up/up`.
- R1 lista rotas conectadas para todas as cinco VLANs e `10.255.0.0/30`.
- SW1 e SW2 listam as VLANs 10, 20, 30, 40 e 99.
- Os trunks permitem todas as cinco VLANs.
- PC-A alcança seu gateway, o SRV1 e a loopback do R2.
- O rastreamento até `198.51.100.1` passa por `10.10.10.1` e `10.255.0.2`.

Salve o arquivo como `network-plus-n10-009-baseline.pkt`. Depois salve uma segunda cópia para cada checkpoint. Não edite o arquivo de linha de base.

### Limites do Packet Tracer e rota de evidências fornecidas

O Packet Tracer não reproduz todas as tecnologias do N10-009. Use o trabalho ao vivo no Packet Tracer apenas onde o dispositivo escolhido oferecer suporte ao comando ou serviço. Use as evidências de amostra preenchidas na lição correspondente para o restante.

| Tópico | Rota do curso |
|---|---|
| **Mapas de cabos, níveis ópticos, OTDR, orçamentos de PoE** | Analise as evidências fornecidas da camada física. Não afirme uma medição simulada. |
| **Temperatura, umidade, água, energia e NetFlow** | Analise as amostras no estilo CSV e os limites fornecidos. |
| **LTE, 5G, levantamentos reais de RF** | Analise os dados de rádio e de levantamento fornecidos. |
| **IAM de nuvem, cobrança, conectividade direta** | Use o projeto local em papel e o fixture de política de rotas fornecido. Nenhuma conta ou cobrança de nuvem é necessária. |
| **SNMPv3, NTS, PTP, syslog TLS, RADIUS avançado** | Use as transcrições de comandos e as amostras de eventos fornecidas quando o Packet Tracer omitir o recurso. |
| **VRRP, balanceadores de carga, clusters, energia, sites de recuperação** | Use o registro de domínio de falha fornecido. Execute apenas failover de link e de rota no Packet Tracer. |
| **Acesso físico, câmeras, crachás, descarte, falha de firmware** | Use registros fictícios. Não trate a exclusão de projeto como controle físico ou sanitização de mídia. |

### Preparação da linha de base

1. Monte o inventário de dispositivos e o mapa de portas exatos.
2. Aplique as configurações do roteador e do switch.
3. Aplique as configurações dos endpoints e da rede sem fio.
4. Execute todos os comandos de verificação da linha de base.
5. Corrija qualquer divergência antes de iniciar o checkpoint 1.
6. Salve a linha de base somente leitura e exporte as configurações dos dispositivos.

**Evidência esperada da linha de base:** Cada endpoint alcança seu gateway. PC-A alcança o SRV1. R1 alcança o R2 em `10.255.0.2`. A tabela MAC do switch lista cada endpoint conectado na porta de acesso esperada.

**Artefato da linha de base:** Salve `00-topology.png`, `00-address-plan.md`, `00-connectivity.txt` e as configurações exportadas. Registre o nome e a versão do simulador.

### Regras dos checkpoints

Cada lição produz um artefato numerado. Cada artefato deve incluir:

- **Registro de mudança** com propósito, dispositivos afetados, risco e etapa de reversão
- **Evidência anterior** de um comando, captura, diagrama, contador ou registro
- **Evidência da falha** a partir da falha controlada atribuída
- **Evidência de recuperação** após a remoção da falha
- **Declaração de limpeza** que nomeia o snapshot restaurado ou a mudança aprovada mantida

Um checkpoint é aprovado quando as evidências esperadas coincidem, a falha é diagnosticada a partir das evidências, o serviço retorna após a limpeza e o artefato nomeado existe.

## Exame Final Prático

Comece a partir de uma cópia de `network-plus-n10-009-baseline.pkt`. Use estas três falhas fixas para que o aluno não precise de um parceiro:

1. No SW2, insira `interface g0/1` e `switchport trunk allowed vlan 10,20,40,99`.
2. No PC-A, abra **Desktop > IP Configuration** e substitua o gateway padrão por `10.10.10.254`.
3. No R2, remova `ip route 10.10.0.0 255.255.0.0 10.255.0.1` e adicione `ip route 10.10.0.0 255.255.0.0 Null0`.

Aplique uma falha por vez sem ler as etapas de reparo abaixo. Salve cada cópia com falha. Diagnostique e repare usando o método do curso.

1. Abra um chamado e registre o escopo, os usuários afetados, os limites de segurança e o horário de início.
2. Desenhe o caminho esperado do pacote.
3. Colete evidências de interface, VLAN, rota, endereço, resolução de nomes e serviço.
4. Classifique pelo menos duas teorias. Teste primeiro a teoria menos disruptiva.
5. Repare cada causa confirmada por meio de um registro de mudança escrito.
6. Verifique o tráfego do usuário, o tráfego de gerenciamento, os logs, o horário e o monitoramento após o reparo.
7. Restaure o snapshot limpo e repita os testes centrais de conectividade.

**Envie:** `final-ticket.md`, `final-topology.png`, `final-before.txt`, `final-captures.pcapng`, `final-changes.md`, `final-after.txt` e `final-configs/`.

**Diagnósticos esperados:** A falha 1 isola o SRV1 enquanto o tráfego da VLAN 10 ainda atravessa o trunk. A falha 2 impede o PC-A de ir além de sua sub-rede local. A falha 3 permite que o tráfego saia do R1, mas quebra o caminho de retorno do R2.

**Verificação do reparo:** Restaure a lista permitida do SW2 para `10,20,30,40,99`, o gateway do PC-A para `10.10.10.1`, remova a rota Null0 do R2 e restaure `ip route 10.10.0.0 255.255.0.0 10.255.0.1`. Repita os comandos da linha de base e compare a saída com `00-connectivity.txt`.

**Critério de aprovação:** Identifique as três falhas, evite mudanças não relacionadas, preserve as evidências antes e depois, restaure todos os serviços necessários, explique cada caminho de pacote e retorne ao estado exato da linha de base.

### Prova prática de encerramento com evidências fornecidas

Se não tiver acesso a um simulador ou à captura de pacotes, faça a prova das três falhas com base nos **registros fornecidos**. Cada linha representa uma execução independente a partir da configuração inicial sem falhas. PC-A e PC-B usam a VLAN 10. O SRV1 usa a VLAN 30, e a interface de loopback pertence ao R2. Aplique os objetivos 2.1, 2.2, 5.1, 5.3 e 5.5. Antes de consultar os diagnósticos esperados acima, registre uma falha provável, uma hipótese alternativa e uma verificação para cada linha.

| Execução | Observações durante a falha |
|---|---|
| **Execução A** | O PC-A alcança o PC-B e o próprio gateway, mas não o SRV1. A lista de VLANs permitidas no enlace tronco do SW1 inclui a VLAN 30. A lista do SW2 inclui as VLANs 10, 20, 40 e 99. A porta de acesso do SRV1 está ativa na VLAN 30. |
| **Execução B** | O PC-A alcança o PC-B e o gateway da configuração inicial pelo endereço IP. O gateway configurado no PC-A é diferente do original. No segmento local, as solicitações ARP para o gateway configurado ficam sem resposta. O PC-A não alcança o SRV1 pelo endereço IP, mas o PC-B consegue. |
| **Execução C** | O PC-A alcança o SRV1, e o R1 alcança a interface de loopback do R2. O R2 registra a chegada de uma solicitação de eco do PC-A. Para chegar ao PC-A, o R2 seleciona a rota sumarizada via `Null0`. O PC-A não recebe resposta. |

**Compare as evidências.** A execução A indica uma restrição no enlace tronco, embora o tráfego da VLAN 10 passe pelo mesmo enlace. A execução B indica um gateway incorreto no PC-A, mesmo com o roteador correto acessível diretamente na rede local. Na execução C, a solicitação chegou ao R2. O R2 descarta a resposta ao selecionar a rota de retorno. A chegada da solicitação elimina a hipótese de falta de rota de ida nessa execução.

**Verifique cada reparo.** Em A, espere encontrar a VLAN 30 nas duas listas de VLANs permitidas e confirmar o acesso ao SRV1 pelo PC-A e pelo PC-B. Em B, o gateway configurado deve coincidir com o original, e o PC-A deve alcançar o SRV1 pelo endereço IP. Em C, o R2 deve selecionar a interface de trânsito do R1 como próximo salto até o PC-A, e o PC-A deve receber a resposta da interface de loopback. Um teste bem-sucedido pelo endereço IP confirma a conectividade com o destino. Se o acesso ao serviço pelo nome ainda falhar, teste o DNS e o serviço separadamente.

**Entregue os registros.** Se não puder exportar a captura, use **`final-packet-evidence.txt`** no lugar de **`final-captures.pcapng`**. Marque cada trecho como `supplied` (fornecido) ou `observed` (observado). Registre o ponto de coleta, a direção do tráfego, o resultado e os limites das conclusões. Se usar apenas os registros fornecidos, desenhe a topologia e documente os resultados e as configurações esperados após os reparos. Para passar no exercício, explique as três falhas e descreva como verificar cada reparo e quais resultados esperar. Marque a restauração dos serviços e a limpeza dos snapshots como não testadas até observar ambas no simulador.

## Escopo Atual do Exame

Os objetivos oficiais do N10-009 listam cinco domínios: Conceitos de Redes com 23%, Implementação de Redes com 20%, Operações de Rede com 19%, Segurança de Redes com 14% e Solução de Problemas de Rede com 24%. Verifique o documento da organização emissora antes de agendar um exame.

- [Objetivos do exame CompTIA Network+ N10-009](https://comptiacdn.azureedge.net/webcontent/docs/default-source/exam-objectives/comptia-network-n10-009-exam-objectives-%284-0%29-%281%29.pdf?sfvrsn=f31cc6c4_4)
- [Objetivos atuais do exame CompTIA Network+ N10-009, versão 6.0 (PDF)](https://lecbyo.files.cmp.optimizely.com/download/35a7403ab73211ef9dcda6f347fbf652)
- [Prefixo de documentação IPv6, RFC 3849](https://www.rfc-editor.org/rfc/rfc3849)

## Cobertura dos objetivos numerados do N10-009

Use esta tabela com o PDF da versão 6.0 em «Escopo Atual do Exame». Cada link leva a uma aula sobre o tópico numerado. Consulte os subtópicos no PDF e anote os exemplos que o simulador não contempla.

| Objetivo | Aulas e conteúdo |
|---|---|
| 1.1 Modelo de referência OSI | [Introdução aos fundamentos de redes](/network-plus/networking-fundamentals-osi-model-topologies-network-types/) |
| 1.2 Dispositivos, aplicações e funções | [Introdução aos dispositivos de rede (em inglês)](https://simeononsecurity.com/network-plus/introduction-to-networking-devices-roles-features-comparison/), [Serviços de rede, opções de conectividade e arquitetura](/network-plus/network-services-connectivity-options-architecture/), [Gerenciamento de largura de banda e QoS (em inglês)](https://simeononsecurity.com/network-plus/bandwidth-management-qos-networkplus-certification-exam-guide/) |
| 1.3 Conceitos e conectividade em nuvem | [Computação em nuvem e conceitos de infraestrutura (em inglês)](https://simeononsecurity.com/network-plus/cloud-computing-infrastructure-concepts/), [Serviços de rede, opções de conectividade e arquitetura](/network-plus/network-services-connectivity-options-architecture/) |
| 1.4 Portas, protocolos, serviços e tipos de tráfego | [Portas, protocolos e serviços de rede (em inglês)](https://simeononsecurity.com/network-plus/mastering-network-ports-protocols-guide-secure-communication-networking/) |
| 1.5 Meios de transmissão e transceptores | [Cabos, conectores e endereçamento IP (em inglês)](https://simeononsecurity.com/network-plus/cables-connectors-ip-addressing-guide/), [Solução de problemas de conectividade de cabos (em inglês)](https://simeononsecurity.com/network-plus/network-plus-course-troubleshooting-cable-connectivity-issues/) |
| 1.6 Topologias, arquiteturas e tipos de rede | [Introdução aos fundamentos de redes](/network-plus/networking-fundamentals-osi-model-topologies-network-types/), [Serviços de rede, opções de conectividade e arquitetura](/network-plus/network-services-connectivity-options-architecture/) |
| 1.7 Endereçamento de rede IPv4 | [Cabos, conectores e endereçamento IP (em inglês)](https://simeononsecurity.com/network-plus/cables-connectors-ip-addressing-guide/) |
| 1.8 Ambientes de rede modernos | [Computação em nuvem e conceitos de infraestrutura (em inglês)](https://simeononsecurity.com/network-plus/cloud-computing-infrastructure-concepts/), [Serviços de rede, opções de conectividade e arquitetura](/network-plus/network-services-connectivity-options-architecture/), [Técnicas de fortalecimento de rede (em inglês)](https://simeononsecurity.com/network-plus/network-plus-course-network-hardening-techniques/) |
| 2.1 Tecnologias de roteamento | [Tecnologias e conceitos de roteamento](/network-plus/routing-technologies-concepts/) |
| 2.2 Tecnologias e recursos de comutação | [Recursos e configurações de comutação Ethernet (em inglês)](https://simeononsecurity.com/network-plus/ethernet-switching-vlans-port-configurations-security/) |
| 2.3 Dispositivos e tecnologias sem fio | [Padrões e tecnologias sem fio](/network-plus/network-plus-course-wireless-standards-technologies/), [Segurança sem fio e acesso de IoT](/network-plus/network-plus-course-wireless-security-iot-access/) |
| 2.4 Instalações físicas | [Fatores ambientais e sensores (em inglês)](https://simeononsecurity.com/network-plus/environmental-factors-sensors-network-monitoring/), [Segurança física e sua importância (em inglês)](https://simeononsecurity.com/network-plus/network-plus-course-importance-of-physical-security/) |
| 3.1 Processos e procedimentos organizacionais | [Planos, procedimentos e políticas (em inglês)](https://simeononsecurity.com/network-plus/network-plus-course-plans-procedures-policies/), [Documentação e políticas (em inglês)](https://simeononsecurity.com/network-plus/network-plus-course-documentation-policies-network-management/), [Gerenciamento de patches e firmware (em inglês)](https://simeononsecurity.com/network-plus/network-plus-course-firmware-and-patch-management/) |
| 3.2 Tecnologias de monitoramento de redes | [Monitoramento e gerenciamento de desempenho (em inglês)](https://simeononsecurity.com/network-plus/network-plus-course-performance-monitoring-management/), [Registros e registro de logs de rede (em inglês)](https://simeononsecurity.com/network-plus/network-plus-course-understanding-importance-network-logs-logging/), [Ferramentas e comandos de software de rede](/network-plus/network-plus-course-network-software-tools-commands/) |
| 3.3 Conceitos de recuperação de desastres | [Disponibilidade e resiliência da rede (em inglês)](https://simeononsecurity.com/network-plus/network-availability-resilience-enhancement/), [Backup e restauração (em inglês)](https://simeononsecurity.com/network-plus/network-plus-course-backup-restore-network-stability-resilience/) |
| 3.4 Serviços de rede IPv4 e IPv6 | [Serviços de rede, opções de conectividade e arquitetura](/network-plus/network-services-connectivity-options-architecture/), [Protocolo de Resolução de Endereços (ARP) e Protocolo de Descoberta de Vizinhos](/network-plus/address-resolution-protocol-arp-neighbor-discovery-protocol-ndp/), [Cabos, conectores e endereçamento IP (em inglês)](https://simeononsecurity.com/network-plus/cables-connectors-ip-addressing-guide/) |
| 3.5 Métodos de acesso e gerenciamento de redes | [Técnicas de fortalecimento de rede (em inglês)](https://simeononsecurity.com/network-plus/network-plus-course-network-hardening-techniques/), [Segurança sem fio e acesso de IoT](/network-plus/network-plus-course-wireless-security-iot-access/), [Ferramentas e comandos de software de rede](/network-plus/network-plus-course-network-software-tools-commands/) |
| 4.1 Conceitos básicos de segurança de redes | [Técnicas de fortalecimento de rede (em inglês)](https://simeononsecurity.com/network-plus/network-plus-course-network-hardening-techniques/), [Segurança física e sua importância (em inglês)](https://simeononsecurity.com/network-plus/network-plus-course-importance-of-physical-security/) |
| 4.2 Ataques de rede e impacto | [Segurança sem fio e acesso de IoT](/network-plus/network-plus-course-wireless-security-iot-access/), [Técnicas de fortalecimento de rede (em inglês)](https://simeononsecurity.com/network-plus/network-plus-course-network-hardening-techniques/), [Solução de problemas gerais de rede (em inglês)](https://simeononsecurity.com/network-plus/network-plus-course-troubleshooting-general-networking-issues/) |
| 4.3 Recursos de segurança e defesas de rede | [Técnicas de fortalecimento de rede (em inglês)](https://simeononsecurity.com/network-plus/network-plus-course-network-hardening-techniques/), [Gerenciamento de patches e firmware (em inglês)](https://simeononsecurity.com/network-plus/network-plus-course-firmware-and-patch-management/), [Segurança sem fio e acesso de IoT](/network-plus/network-plus-course-wireless-security-iot-access/) |
| 5.1 Metodologia de solução de problemas | [Metodologia de solução de problemas de rede](/network-plus/network-troubleshooting-methodology/) |
| 5.2 Problemas de cabeamento e interfaces físicas | [Solução de problemas de conectividade de cabos (em inglês)](https://simeononsecurity.com/network-plus/network-plus-course-troubleshooting-cable-connectivity-issues/), [Ferramentas e comandos de software de rede](/network-plus/network-plus-course-network-software-tools-commands/) |
| 5.3 Problemas em serviços de rede | [Serviços de rede, opções de conectividade e arquitetura](/network-plus/network-services-connectivity-options-architecture/), [Solução de problemas gerais de rede (em inglês)](https://simeononsecurity.com/network-plus/network-plus-course-troubleshooting-general-networking-issues/) |
| 5.4 Problemas de desempenho | [Monitoramento e gerenciamento de desempenho (em inglês)](https://simeononsecurity.com/network-plus/network-plus-course-performance-monitoring-management/), [Solução de problemas gerais de rede (em inglês)](https://simeononsecurity.com/network-plus/network-plus-course-troubleshooting-general-networking-issues/) |
| 5.5 Ferramentas ou protocolos adequados | [Ferramentas e comandos de software de rede](/network-plus/network-plus-course-network-software-tools-commands/), [Metodologia de solução de problemas de rede](/network-plus/network-troubleshooting-methodology/) |

### Mapeamento adicional dos subtópicos da versão 6.0

Consulte também estas aulas ao conferir os itens indicados no documento oficial da versão 6.0.

| Item do objetivo | Aulas de referência |
|---|---|
| 3.2 Espelhamento de portas e versões do SNMP | [Recursos e configurações de comutação Ethernet (em inglês)](https://simeononsecurity.com/network-plus/ethernet-switching-vlans-port-configurations-security/), [Técnicas de fortalecimento de rede (em inglês)](https://simeononsecurity.com/network-plus/network-plus-course-network-hardening-techniques/) |
| 3.5 VPNs sem cliente, com túnel dividido e com túnel completo, servidores de salto e gerenciamento em banda ou fora de banda | [Serviços de rede, opções de conectividade e arquitetura](/network-plus/network-services-connectivity-options-architecture/), [Ferramentas e comandos de software de rede](/network-plus/network-plus-course-network-software-tools-commands/) |
| 4.1 Sistemas de engodo e localização dos dados | [Métodos de detecção e prevenção (em inglês)](https://simeononsecurity.com/network-plus/network-plus-course-detection-prevention-methods/), [Documentação e políticas (em inglês)](https://simeononsecurity.com/network-plus/network-plus-course-documentation-policies-network-management/) |
| 4.2 Salto entre VLANs, busca de informações no lixo e observação por cima do ombro | [Métodos de detecção e prevenção (em inglês)](https://simeononsecurity.com/network-plus/network-plus-course-detection-prevention-methods/), [Segurança física e sua importância (em inglês)](https://simeononsecurity.com/network-plus/network-plus-course-importance-of-physical-security/) |
| 5.4 Roaming sem fio | [Padrões e tecnologias sem fio](/network-plus/network-plus-course-wireless-standards-technologies/) |
| 5.5 Gerador de tons e localizador visual de falhas | [Solução de problemas de conectividade de cabos (em inglês)](https://simeononsecurity.com/network-plus/network-plus-course-troubleshooting-cable-connectivity-issues/) |

## Escopo do simulado

O banco de questões de Network+ indicado contém 68 perguntas. As aulas e as tabelas desta página abrangem mais tópicos. O banco sozinho não comprova a cobertura de todos os objetivos do N10-009. Use os objetivos oficiais como lista de verificação e registre um exemplo resolvido ou uma decisão de diagnóstico para cada tópico marcado como estudado.
