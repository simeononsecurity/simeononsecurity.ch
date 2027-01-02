---
title: "CompTIA Network+ N10-009: rastreamento de pacotes OSI e verificação de túneis"
date: 2023-07-01
lastmod: 2027-01-02
toc: true
draft: false
description: "Rastreie pacotes em VLANs e redes virtuais. Verifique o encaminhamento GRE e a proteção IPsec para N10-009."
genre: ["CompTIA Network+", "N10-009", "Redes de computadores", "Curso de certificação"]
tags: ["CompTIA Network+", "N10-009", "Rastreamento de pacotes no modelo OSI e projeto de redes", "Laboratório de redes", "Diagnóstico de redes", "Preparação para a prova"]
cover: "/img/cover/A_symbolic_illustration_of_interconnected_nodes.webp"
coverAlt: "Ilustração de um conjunto de nós interligados."
coverCaption: "Conexões entre nós de uma rede."
---

[Volte ao curso Network+](/network-plus-start)

Os **fundamentos de rede** ajudam a explicar como uma página chega ao navegador. Acompanhe os dados pelo **modelo OSI** e pelo **encapsulamento**. Em seguida, compare as **topologias de rede** e observe o que muda quando um enlace falha.

## Modelo OSI e encapsulamento

O **modelo OSI (interconexão de sistemas abertos)** organiza as funções de comunicação em sete camadas. Cada camada presta serviços à camada acima e se apoia na inferior. Use o modelo para identificar onde procurar evidências durante uma falha.

### Camadas do modelo OSI

{{< youtube id="G7aVKgGUe9c" >}}

1. **Camada 1: física**. Transmite bits por sinais em cabos metálicos, fibras ópticas ou enlaces sem fio.

2. **Camada 2: enlace de dados**. Transporta quadros entre interfaces ligadas ao mesmo enlace. Um receptor Ethernet usa a sequência de verificação do quadro (FCS) e descarta quadros que falham na verificação.

3. **Camada 3: rede**. Encaminha pacotes entre redes com base no **endereçamento IP** e nas decisões de **roteamento**. Filas em roteadores também ajudam a identificar **congestionamento**.

4. **Camada 4: transporte**. Leva dados entre pontos de comunicação de aplicações. O TCP usa confirmações e retransmissões para entregar em ordem. O UDP envia datagramas sem garantia de entrega. [RFC 768](https://www.rfc-editor.org/rfc/rfc768)

5. **Camada 5: sessão**. Estabelece, mantém e encerra sessões. Inclui **controle de diálogo** e **sincronização**.

6. **Camada 6: apresentação**. Trata a **sintaxe** e a **semântica** dos dados. Inclui **criptografia**, **compactação** e **formatação** para o destinatário interpretar o conteúdo.

7. **Camada 7: aplicação**. Oferece serviços de comunicação a aplicações de **e-mail**, **transferência de arquivos**, **navegação web** e **acesso remoto**.

### Encapsulamento e desencapsulamento no modelo OSI

{{< youtube id="_fPzeQ9PHhA" >}}

Durante o encapsulamento, os protocolos acrescentam cabeçalhos e, quando aplicável, campos no final da unidade de dados. No destino, o desencapsulamento interpreta esses campos e extrai a carga útil entregue à camada seguinte.

Observe os campos em cada unidade de dados:

- **Cabeçalho Ethernet**. Contém os endereços MAC de origem e destino e um campo de tipo ou comprimento. A FCS fica no final do quadro.

- **Cabeçalho de protocolo da Internet (IP)**. Contém os endereços IP de origem e destino. No IPv4, inclui campos como identificação e tempo de vida (TTL).

- **Cabeçalhos de TCP e UDP**. Ambos incluem portas e soma de verificação. O TCP inclui número de sequência. O UDP inclui comprimento.

- **Sinalizadores TCP**. Identificam ações de controle, como iniciar uma conexão, confirmar dados e encerrar a conexão.

- **Carga útil**. São os dados transportados, como partes de uma página, uma mensagem de e-mail ou um arquivo de mídia.

- **Unidade máxima de transmissão (MTU)**. Limita o tamanho do pacote que atravessa um enlace sem fragmentação.

## Topologias de rede e suas características

{{< youtube id="zbqrNg4C98U" >}}

A topologia descreve a disposição física ou lógica dos equipamentos e suas ligações. Compare custo, tolerância a falhas e capacidade de expansão antes de escolher um desenho.

### Malha

Em uma **malha completa**, cada nó tem um enlace direto a todos os outros. Em uma **malha parcial**, apenas alguns pares têm enlaces diretos. Caminhos redundantes ajudam na disponibilidade e exigem mais configuração. Desenhe os enlaces antes de avaliar o efeito de uma falha.

### Topologia em estrela com nó central {#estrela-e-hub-and-spoke}

Em uma **estrela**, todos os equipamentos se ligam a um ponto central, como um switch. Essa disposição facilita a administração, mas uma falha no ponto central derruba os enlaces que dependem dele.

### Barramento

Em um **barramento**, os nós compartilham um único meio de comunicação. Os dados percorrem o meio e cada nó trata os quadros destinados a ele. O custo é baixo e a capacidade de expansão é limitada.

### Anel

Em um **anel**, cada nó se liga aos vizinhos e o último se liga ao primeiro. Um anel simples pode encaminhar em um sentido. Os mecanismos de acesso e a recuperação de falhas dependem da implementação.

### Topologia híbrida

Uma **topologia híbrida** combina desenhos. Por exemplo, anéis interligam pontos de concentração e os dispositivos finais se ligam em estrela.

## Tipos de rede e características

{{< youtube id="6a-roIeJ_a4" >}}

Use a extensão geográfica, a função e a forma de fornecer os recursos para classificar uma rede.

### Rede ponto a ponto (P2P)

Em uma **rede ponto a ponto (P2P)**, os dispositivos comunicam entre si sem depender de um servidor central. Exemplos incluem compartilhamento de arquivos e sistemas distribuídos.

### Rede cliente-servidor

Em uma **rede cliente-servidor**, um cliente solicita um recurso e um servidor fornece o serviço. Esse modelo facilita o controle central de acesso e recursos em empresas.

### Rede local (LAN)

Uma **rede local (LAN)** abrange uma área limitada, como uma casa ou prédio. Os dispositivos compartilham recursos, como arquivos e impressoras.

### Rede metropolitana (MAN)

Uma **rede metropolitana (MAN)** conecta LANs em uma cidade ou região metropolitana, como as redes de filiais ou campi próximos.

### Rede de longa distância (WAN)

Uma **rede de longa distância (WAN)** interliga redes em regiões ou países. A conexão pode passar por linhas dedicadas, satélites e enlaces ópticos.

### Rede local sem fio (WLAN)

Uma **rede local sem fio (WLAN)** conecta dispositivos por rádio em uma área limitada. Redes Wi-Fi em casas, escritórios e espaços públicos são exemplos.

### Rede pessoal (PAN)

Uma **rede pessoal (PAN)** cobre o espaço próximo a uma pessoa. Pode ligar o telefone a dispositivos vestíveis ou outros acessórios.

### Rede de campus (CAN)

Uma **rede de campus (CAN)** conecta prédios e áreas externas de uma instituição, como uma universidade ou parque empresarial.

### Rede de armazenamento (SAN)

Uma **rede de armazenamento (SAN)** oferece um caminho especializado de alta velocidade entre servidores e armazenamento compartilhado, como conjuntos de discos.

### Rede de longa distância definida por software (SD-WAN)

A **SD-WAN** gerencia enlaces de longa distância por software. Políticas centralizadas selecionam caminhos de acordo com o tipo de tráfego e as condições dos enlaces.

### Comutação de rótulos multiprotocolo (MPLS)

A **comutação de rótulos multiprotocolo (MPLS)** encaminha tráfego por rótulos. Operadoras a empregam para direcionar pacotes e fornecer serviços. Proteja separadamente a confidencialidade e a integridade, pois MPLS não cifra nem autentica os pacotes por si só.

### Encapsulamento de roteamento genérico multiponto (mGRE)

O **mGRE** encapsula pacotes e permite usar uma interface de túnel para vários pontos remotos. Em redes privadas que exigem confidencialidade, proteja o tráfego com uma camada de criptografia adequada.

### Verifique o que um túnel GRE protege (objetivos 1.4 e 1.8) {#verify-gre-forwarding-and-ipsec-protection}

No registro de laboratório, a filial alcança o concentrador pela rede subjacente. O concentrador desencapsula um pacote GRE de teste e o encaminha à sub-rede de testes. Os dois gateways informam que não há associação de segurança IPsec para esse tráfego, embora a política exija criptografia IPsec.

Registre que o encaminhamento de teste funcionou. O requisito de criptografia continua pendente. Após a mudança aprovada, confirme a criptografia na associação correspondente, verifique os seletores de tráfego e compare os contadores de pacotes protegidos durante o mesmo teste. GRE encapsula pacotes. A criptografia exige um mecanismo separado.

[Cabeçalho GRE e carga útil](https://www.rfc-editor.org/rfc/rfc2784.html#section-2) · [Associações de segurança IPsec](https://www.rfc-editor.org/rfc/rfc4301.html#section-4.1)

## Conceitos de redes virtuais

{{< youtube id="A29g5-Os-u8" >}}

A virtualização fornece interfaces, comutadores e funções de rede em software.

### Comutador virtual (vSwitch)

Um **comutador virtual (vSwitch)** opera por software, por exemplo em um hipervisor. Liga máquinas virtuais entre si e pode conectá-las à rede física.

### Interface de rede virtual (vNIC)

Uma **interface de rede virtual (vNIC)** é o adaptador apresentado à máquina virtual. Costuma ligar a máquina a um comutador virtual que dá acesso à rede física.

### Virtualização de funções de rede (NFV)

A **virtualização de funções de rede (NFV)** executa funções como roteadores, firewalls e balanceadores como software em servidores de uso geral. Compare os requisitos de desempenho e de operação com os de equipamentos dedicados.

### Hipervisor

Um **hipervisor** fornece recursos virtuais e administra máquinas virtuais. A abstração do hardware permite que várias máquinas compartilhem o servidor físico.

### Identifique a VLAN incorreta em um comutador virtual {#find-virtual-switch-vlan-mismatch}

Resolva o caso com os registros fornecidos, sem simulador. O comutador virtual do laboratório não tem enlace físico ascendente. Duas máquinas virtuais na `VLAN 20` se comunicam. Uma terceira usa a mesma sub-rede IPv4, mas está conectada à `VLAN 30` e não alcança as outras. O laboratório não roteia tráfego entre essas VLANs.

Compare a conexão da interface virtual da terceira máquina com sua atribuição aprovada à `VLAN 20`. Após a correção aprovada, verifique a comunicação entre as máquinas previstas e confirme que outra máquina na `VLAN 30` continua isolada. Neste laboratório, o caminho no mesmo host funciona sem enlace físico ascendente. [Guia do NIST sobre segmentação de redes virtuais](https://csrc.nist.gov/pubs/sp/800/125/b/final)

## Conexões de provedores

{{< youtube id="M2cJtZXJrpE" >}}

Compare os meios de acesso usados por provedores. Confirme se a operadora atende o local e qual capacidade está disponível.

### Satélite

Um **enlace por satélite** transmite dados a longas distâncias. É uma opção para locais onde faltam outras conexões.

### Linha digital de assinante (DSL)

A **linha digital de assinante (DSL)** transmite dados pelo par de cobre da linha telefônica. A velocidade depende do perfil e da qualidade da linha.

### Cabo coaxial

A **internet a cabo** usa a infraestrutura de distribuição de televisão por cabo coaxial. Capacidade, disponibilidade e compartilhamento do segmento variam por serviço.

### Linha dedicada

Uma **linha dedicada** liga dois locais por um serviço ponto a ponto. Oferece capacidade previsível. Proteja tráfego sensível com criptografia.

### Rede óptica metropolitana

Uma **rede óptica metropolitana** usa fibra para conectar locais na mesma região urbana. É adequada para serviços que exigem alta capacidade e baixa latência.

______

O **modelo OSI** ajuda a localizar funções de comunicação. Compare **topologias** para prever as falhas que afetam o serviço. Use **tipos de rede**, **recursos virtuais** e **conexões de provedores** para relacionar o desenho aos requisitos.

Referências
- [Modelo OSI, Cisco](https://learningnetwork.cisco.com/s/article/osi-model-reference-chart)
- [Como funciona a internet, Universidade Stanford](https://web.stanford.edu/class/msande91si/www-spr04/readings/week1/InternetWhitepaper.htm)
- [Objetivos vigentes do N10-009, versão 6.0 (PDF)](https://lecbyo.files.cmp.optimizely.com/download/35a7403ab73211ef9dcda6f347fbf652)


## Objetivos da prova sobre topologia e direção do tráfego

Em um campus de três camadas, o acesso conecta dispositivos, a distribuição agrega os switches e aplica políticas, e o núcleo transporta tráfego. Um núcleo colapsado combina distribuição e núcleo. Em uma topologia spine-leaf, cada leaf se conecta a todos os spines, com caminhos previsíveis para o tráfego leste-oeste entre servidores. O tráfego norte-sul cruza os limites do centro de dados. No modelo hub-and-spoke, o tráfego das filiais passa pelo ponto central. Compare caminho, domínio de falha e custo de expansão.

### Acompanhe uma solicitação pelo modelo (objetivos 1.1 e 1.6)

O PC-A pede uma página ao SRV1 via R1. A fiação forma uma **estrela** em torno de cada switch de acesso. O enlace separado entre R1 e R2 é **ponto a ponto**. A solicitação para o servidor local segue de R1 para a rede do SRV1 sem passar por R2.

| Camada | Evidência a identificar |
|---|---|
| Física e enlace | O sinal transporta um quadro Ethernet para o MAC do gateway. A FCS está no **final do quadro**. R1 monta um novo quadro na rede de saída. |
| Rede e transporte | O IP de destino continua sendo o do SRV1. O TCP tem portas e números de sequência. No UDP, o cabeçalho tem portas, comprimento e soma de verificação. |
| Sessão, apresentação e aplicação | Continuidade da sessão, codificação de texto e resposta HTTP são funções distintas. Verifique cada uma além de confirmar a conexão TCP. |

**Verifique o diagnóstico.** O navegador recebe sucesso HTTP e mostra caracteres ilegíveis. Compare a codificação declarada com a real. O modelo atribui essa função à apresentação, mesmo quando o aplicativo decodifica o texto.

**Separe as observações (1.1).** O switch registrou oito novos erros FCS no recebimento. Compare os contadores nas duas pontas e examine o enlace antes de atribuir a causa. Um cabeçalho UDP sem número de sequência está correto. Para avaliar a ordem das mensagens, confira os metadados de sequência da aplicação, quando existirem.

## Próximos passos

Leia [Cabos, conectores e endereçamento IP (em inglês)](https://simeononsecurity.com/network-plus/cables-connectors-ip-addressing-guide/) ou volte ao [curso Network+](/network-plus-start/).

## Laboratório progressivo, etapa 02: OSI e redes modernas

Amplie a [topologia compartilhada](/network-plus-start/#laboratório-progressivo-n10-009) em uma cópia isolada do simulador. Salve a situação inicial como `02-before`.

**Monte e verifique.** Prepare um diagrama, configuração, captura, registro, chamado ou teste sobre PDUs, endereços MAC e IP, encapsulamento, SD-WAN, VXLAN, provisionamento automático, confiança zero, SASE, SSE, pilha dupla, túneis e NAT64. Vincule cada escolha a um equipamento da topologia. Registre a previsão e o resultado observado.

### Introduza uma falha e recupere o serviço

Desative o enlace de SW1 para R1. Compare a interrupção em uma estrela e em malhas completa e parcial. Restaure o enlace.

### Entrega e critério de aprovação

Entregue **`02-networking-fundamentals-osi-model-topologies-network-types.md`** com objetivo, nós afetados, risco, reversão, evidências do estado inicial, da falha e da recuperação, e confirmação da limpeza.

**Aprovado.** O registro cobre os temas, sustenta o diagnóstico e comprova o serviço restaurado e a limpeza.

[Etapa anterior (em inglês)](https://simeononsecurity.com/network-plus/introduction-to-networking-devices-roles-features-comparison/) | [Etapa seguinte (em inglês)](https://simeononsecurity.com/network-plus/cables-connectors-ip-addressing-guide/)

### Procedimento repetível e exemplo

Use o **modo de simulação**. Crie uma PDU simples de PC-A para SRV1 para gerar um pedido de eco ICMP. Se o endereço ainda não estiver resolvido, ARP pode aparecer primeiro. Compare os detalhes de entrada e saída em R1. Os MACs de origem e destino mudam, enquanto `10.10.10.10` e `10.10.30.10` continuam sendo os endereços IPv4 finais. O TTL diminui durante o encaminhamento.

Em outro teste, ative HTTP em SRV1 e no navegador de PC-A abra `http://10.10.30.10/`. Inclua TCP e HTTP no filtro. Registre a abertura da conexão, o pedido HTTP e a resposta da página. O eco comprova o alcance via IP conforme a política do laboratório. A página aberta comprova a recuperação do serviço web. [Laboratório de PDU simples da Cisco](https://contenthub.netacad.com/legacy/I2PT/1.1/en/course/files/3.1.1.3%20Packet%20Tracer%20-%20Explore%20Network%20Functionality%20Using%20PDUs.pdf) · [Laboratório HTTP da Cisco](https://www.netacad.com/authoring-resources/courses/ff9e491c-49be-4734-803e-a79e6e83dab1/81e2c0bd-a702-5664-a945-dd7059cb0735/en-US/assets/3.5.5-packet-tracer---investigate-the-tcp-ip-and-osi-models-in-action.pdf_en-US_fc8920d4-7025-4939-b4b8-fcb9039dda8b.pdf)

Estude SD-WAN, VXLAN, provisionamento automático, confiança zero, SASE, SSE e NAT64 usando os requisitos abaixo. Esta configuração do Packet Tracer não implementa esses serviços.

### Compare a interrupção em diferentes topologias (objetivo 1.6)

Marque o caminho de PC-A a SRV1 via SW1 e R1. Desative apenas o enlace SW1–R1 na cópia do simulador. O usuário da VLAN 10 perde o caminho roteado. O segundo enlace SW1–SW2 tem outra função e não oferece um gateway alternativo. Verifique o alcance e a abertura da página antes, durante e depois da recuperação.

Desenhe uma malha parcial com caminho alternativo ao gateway e outra completa com enlaces diretos entre todos os nós desenhados. Risque um enlace em cada desenho e trace um caminho sobrevivente. Depois retire o único roteador e repita. A redundância depende das decisões de encaminhamento. Um gateway único continua sendo um ponto de falha.

### Escolha um desenho de rede moderno (objetivo 1.8)

Use os requisitos fornecidos como exercício de projeto. Relacione cada requisito a um elemento da topologia e indique a evidência necessária para aceitar a solução.

| Requisito fornecido | Decisão de projeto | Evidência de aceitação |
|---|---|---|
| R2 tem fibra e acesso celular. A voz tem um limite de perdas. | A política de SD-WAN escolhe um enlace conforme o aplicativo e as medições. | O caminho da voz muda quando o enlace preferido ultrapassa o limite de perdas. |
| Dois locais precisam transportar um segmento Ethernet de um locatário por uma interconexão roteada. | VXLAN encapsula os quadros do locatário sobre a rede roteada. | Os pontos usam o identificador correto. Outro locatário permanece isolado. |
| O switch que substitui SW2 precisa usar o registro aprovado no inventário. | O provisionamento automático aplica a configuração após autenticar o equipamento. | Inventário e registro de inscrição concordam quanto a dispositivo, local e revisão. |
| Um operador remoto precisa consultar o painel de gestão. | A confiança zero avalia usuário, dispositivo e ação com política explícita. | O operador lê o painel e recebe uma negativa ao tentar alterar a configuração. |
| Usuários remotos precisam de filtro web e acesso controlado. A filial também precisa escolher caminhos WAN. | SSE oferece os serviços de segurança. SASE os reúne com a conectividade WAN. | A política de segurança vale nos dois casos. A filial registra a seleção do caminho. |
| PC-A e SRV1 precisam das duas famílias durante a migração. | A pilha dupla mantém IPv4 e IPv6 em paralelo. | O serviço funciona em testes separados para cada família. |
| O tráfego IPv6 precisa cruzar um segmento IPv4 entre roteadores compatíveis. | Um túnel IPv6 sobre IPv4 leva os pacotes pelo segmento. | A captura mostra um cabeçalho IPv4 externo e um pacote IPv6 interno. |
| Um cliente só com IPv6 precisa acessar pelo nome um serviço só com IPv4. | DNS64 gera um endereço IPv6 sintético e NAT64 traduz o fluxo para IPv4. | Verifique a resposta DNS, o fluxo IPv4 traduzido e o retorno do serviço. |

Para ver um caso de filial mais completo, leia as [decisões de rede na nuvem (em inglês)](https://simeononsecurity.com/network-plus/cloud-computing-infrastructure-concepts/#choose-a-policy-for-a-new-branch-objective-18).

### Referências principais

- [Objetivos do exame CompTIA Network+ N10-009](https://comptiacdn.azureedge.net/webcontent/docs/default-source/exam-objectives/comptia-network-n10-009-exam-objectives-%284-0%29-%281%29.pdf?sfvrsn=f31cc6c4_4)
- [Objetivos vigentes do N10-009, versão 6.0 (PDF)](https://lecbyo.files.cmp.optimizely.com/download/35a7403ab73211ef9dcda6f347fbf652)
