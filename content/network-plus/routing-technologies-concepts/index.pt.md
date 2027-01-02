---
title: "CompTIA Network+ N10-009: seleção de rotas e redundância de gateways · QoS"
date: 2023-07-07
lastmod: 2027-01-01
toc: true
draft: false
description: "Compare a preferência de rotas, o prefixo mais longo e a comutação de gateway. Verifique OSPF no laboratório N10-009. Examine as filas de QoS."
genre: ["CompTIA Network+", "N10-009", "Redes de computadores", "Curso de certificação"]
tags: ["CompTIA Network+", "N10-009", "Roteamento", "Laboratório de redes", "Diagnóstico de redes", "Preparação para a prova"]
cover: "/img/cover/An_illustration_of_interconnected_network_devi.webp"
coverAlt: "Ilustração de equipamentos de rede interligados que trocam dados."
coverCaption: "Escolha de rotas e encaminhamento na rede"
---

[Volte ao curso Network+](/network-plus-start)

## Introdução

Para que um pacote atravesse redes distintas, o roteador precisa de uma rota válida para o destino. Esta lição apresenta RIP, OSPF, EIGRP e BGP, os protocolos de estado de enlace e vetor de distância, as rotas estáticas e padrão e a função de cada dispositivo.

{{< youtube id="YRzr56cwgCg" >}}

## Protocolos de roteamento dinâmico

Esses protocolos trocam informações sobre rotas. Quando muda a topologia ou cai um enlace, os roteadores recalculam os caminhos disponíveis.

### Protocolo de informação de roteamento (RIP) {#routing-internet-protocol-rip}

O RIP é um protocolo de vetor de distância cuja métrica padrão é a contagem de saltos. A métrica 16 indica que o destino está inalcançável. RIPv2 transporta rotas IPv4. RIPng é o protocolo separado para IPv6. [Especificação do RIPv2](https://www.rfc-editor.org/rfc/rfc2453) · [Especificação do RIPng](https://www.rfc-editor.org/rfc/rfc2080)

### Primeiro caminho mais curto (OSPF)

O OSPF é um protocolo de estado de enlace. Ele calcula caminhos com o algoritmo de Dijkstra. O custo é atribuído à saída de cada interface, e o OSPF prefere a rota com menor soma de custos. Alguns dispositivos calculam o custo padrão a partir da largura de banda da interface. O padrão do OSPF não combina largura de banda, atraso e confiabilidade em uma única métrica. Confira a largura de banda de referência e os custos configurados. [RFC 2328, seção 16](https://www.rfc-editor.org/rfc/rfc2328#section-16)

### Protocolo aprimorado de roteamento interno (EIGRP)

A Cisco desenvolveu o EIGRP, um protocolo avançado de vetor de distância. Alguns materiais o chamam de híbrido. O EIGRP usa o algoritmo de atualização difusa (DUAL), aceita balanceamento entre rotas de custos desiguais e permite resumir rotas.

### Roteamento entre sistemas autônomos com BGP {#protocolo-de-gateway-de-fronteira-bgp}

O BGP troca rotas entre sistemas autônomos (AS). A decisão considera a política e os atributos de caminho, como a sequência de sistemas autônomos que o anúncio percorreu. Uma política pode preferir um caminho que não seja o mais curto.

## Estado de enlace, vetor de distância e protocolos chamados híbridos

Os protocolos variam conforme o tipo de informação que compartilham e como calculam caminhos.

### Protocolos de estado de enlace

O OSPF troca dados sobre os enlaces. Dentro de uma área, os roteadores mantêm um banco de dados sincronizado do estado dos enlaces e calculam os caminhos pelos custos. Os roteadores de fronteira anunciam prefixos acessíveis entre áreas.

### Protocolos de vetor de distância

O RIP troca informações de rotas com vizinhos e compara a quantidade de saltos. Os anúncios fornecem uma visão indireta da rede. Informações desatualizadas podem gerar loops durante a convergência.

### Protocolos chamados híbridos

Alguns materiais usam esse termo para o EIGRP. Ele mantém uma tabela de topologia com destinos e caminhos reportados por vizinhos. O DUAL calcula quais caminhos usar. Essa tabela difere do mapa de enlaces do OSPF.

## Roteamento estático e rotas padrão

Uma rota estática é inserida manualmente para alcançar uma rede. É útil em redes pequenas ou em trechos com caminhos previsíveis que precisam ser controlados.

A rota padrão é usada quando nenhuma rota instalada mais específica corresponde ao destino. Ela costuma apontar para o roteador de saída.

## Distância administrativa, roteamento exterior e interior e tempo de vida

{{< youtube id="HR59xk4umWY" >}}

### Distância administrativa

A distância administrativa (AD) classifica fontes que oferecem rotas utilizáveis para o mesmo prefixo. O padrão do Cisco IOS é 110 para OSPF e 120 para RIP. Para um prefixo idêntico, a rota OSPF tem preferência. A distância é local e configurável. Compare métricas dentro do mesmo protocolo. [Referência da Cisco sobre distância administrativa](https://www.cisco.com/c/en/us/support/docs/ip/border-gateway-protocol-bgp/15986-admin-distance.html)

### Roteamento exterior e interior

O BGP troca rotas entre sistemas autônomos, como redes de provedores e organizações. Os protocolos internos RIP, OSPF e EIGRP são usados dentro de um sistema autônomo.

### Tempo de vida (TTL)

O TTL do IPv4 limita a permanência do pacote em trânsito. Cada roteador que encaminha um pacote IPv4 decrementa o campo em pelo menos uma unidade. O IPv6 usa o limite de saltos (Hop Limit), decrementado em uma unidade por nó de encaminhamento. Descartar pacotes quando o valor chega a zero limita o impacto dos loops. [Requisitos de encaminhamento IPv4](https://www.rfc-editor.org/rfc/rfc1812#section-5.2.4.3) · [Especificação do cabeçalho IPv6](https://www.rfc-editor.org/rfc/rfc8200#section-3)

O roteamento escolhe o caminho. As políticas de qualidade de serviço classificam, marcam, limitam ou programam o tráfego. A ordem depende do dispositivo e da política. Veja [Gerenciamento de largura de banda e QoS (em inglês)](https://simeononsecurity.com/network-plus/bandwidth-management-qos-networkplus-certification-exam-guide/#shape-or-police-a-traffic-burst) para estudar condicionamento, policiamento, marcação e filas.

## Gerenciamento de largura de banda

### Modelagem de tráfego

A modelagem atrasa pacotes acima da taxa configurada em uma fila finita. Uma fila cheia descarta novos pacotes. Registre a direção do tráfego e a taxa aprovada para o enlace antes de avaliar o ajuste.

### Qualidade de serviço (QoS)

A política de QoS classifica o tráfego e define como as filas serão atendidas quando disputarem capacidade. Estabeleça limites para as outras classes continuarem avançando.

### Verifique o atraso na fila de saída {#verify-egress-queue-delay}

Durante um backup, aumenta o atraso das chamadas e enche a fila de saída do enlace da filial. Os registros de roteamento indicam o mesmo próximo salto antes e durante a cópia.

Compare o atraso e a perda de pacotes por classe nos dois períodos. Teste no laboratório a política de prioridade do tráfego de voz aprovado com o backup em andamento. Registre o atraso das chamadas, a taxa de transferência do backup, os descartes na fila e o próximo salto.

## Comparação e posicionamento dos equipamentos

Distribua os dispositivos na rede conforme o trabalho de cada um.

- **Roteadores**: Encaminham pacotes entre redes na camada 3. Escolhem uma rota para o endereço IP de destino.
- **Comutadores**: Na camada 2, encaminham quadros dentro da rede local com base em endereços MAC.
- **Firewalls**: Aplicam regras de segurança ao inspecionar o tráfego e permitir ou bloquear conexões.
- **Balanceadores de carga**: Distribuem solicitações entre vários servidores e ajudam a manter o serviço disponível.
- **Pontos de acesso**: Conectam dispositivos sem fio à rede cabeada.

O posicionamento depende do desenho da rede. **Roteadores** conectam redes e podem ficar na borda. **Comutadores** conectam dispositivos na rede local. **Firewalls** estabelecem limites entre redes. **Balanceadores de carga** ficam diante dos servidores que atendem ao mesmo serviço. **Pontos de acesso** são posicionados conforme as medições de cobertura.

______

## Revisão

As **tecnologias de roteamento** relacionam caminhos, destinos e dispositivos. **Protocolos de roteamento dinâmico** como **RIP, OSPF, EIGRP e BGP** trocam informações para acompanhar mudanças na rede. **Estado de enlace, vetor de distância e protocolos chamados híbridos** empregam métodos diferentes. **Rotas estáticas e padrão** dão controle sobre caminhos definidos manualmente. O **gerenciamento de largura de banda** e técnicas como **condicionamento de tráfego e QoS** orientam filas e prioridades. Posicione os equipamentos conforme sua função.

Pratique **seleção de rotas** e verifique **quais caminhos e serviços voltam a funcionar** depois de uma falha.

## Objetivos da prova sobre seleção de rotas e redundância

A instalação de rotas e o encaminhamento de pacotes são decisões separadas. O protocolo aplica sua métrica e política para escolher candidatos a cada prefixo. Para instalar uma rota, o roteador compara candidatos utilizáveis para aquele mesmo prefixo com a preferência ou distância administrativa. Ao encaminhar um pacote, usa a correspondência mais longa na base de encaminhamento (FIB). A rota padrão vale se não houver uma correspondência mais específica.

O N10-009 cita BGP, EIGRP e OSPF como exemplos de protocolos dinâmicos. EIGRP usa vetor de distância avançado, ainda que alguns materiais o chamem de híbrido. RIP e RIPng servem para comparação. RIPv2 carrega rotas IPv4 e RIPng carrega rotas IPv6.

A tradução de endereços (NAT) altera endereços quando o tráfego cruza um limite. A tradução de endereços e portas (PAT) também usa as portas de transporte, permitindo que vários dispositivos internos compartilhem um endereço externo. Um protocolo de redundância de primeiro salto (FHRP) permite que vários gateways ofereçam aos clientes um endereço IP virtual (VIP) compartilhado. Subinterfaces permitem que uma interface física carregue várias redes lógicas com etiquetas. No laboratório, registre qual dispositivo executa cada função, o sentido da tradução, o gateway do cliente e o que acontece quando um gateway falha. A topologia inicial do Packet Tracer tem apenas um gateway interno. Analise a comutação com os registros fornecidos.

Os [objetivos oficiais do N10-009](https://comptiacdn.azureedge.net/webcontent/docs/default-source/exam-objectives/comptia-network-n10-009-exam-objectives-%284-0%29-%281%29.pdf?sfvrsn=f31cc6c4_4) separam os temas cobrados dos exemplos complementares.
- [Objetivos vigentes do N10-009, versão 6.0 (PDF)](https://lecbyo.files.cmp.optimizely.com/download/35a7403ab73211ef9dcda6f347fbf652)

______

### Leia os registros de encaminhamento e comutação (objetivo 2.1)

Há uma rota padrão e uma rota instalada para `192.0.2.0/24`. Um pacote com destino a `192.0.2.40` segue a /24 porque o **comprimento do prefixo** escolhe a melhor correspondência entre rotas instaladas. A distância administrativa compara fontes que anunciam o mesmo prefixo na instalação. Uma distância menor da rota padrão não substitui a /24.

**Verificação de tradução.** Dois clientes internos acessam o mesmo serviço remoto usando o mesmo número de porta de origem. No registro de PAT, os dois usam o mesmo endereço externo, com portas de origem traduzidas diferentes. Cada resposta volta ao cliente certo. Um NAT estático de um para um dedica um endereço traduzido a um endereço interno. A topologia inicial não possui um serviço externo distinto depois de R2. Use os registros como exercício no papel.

Use este registro fictício de **FHRP** na etapa. Os dois gateways existem apenas no exercício no papel.

| Observação | Antes da manutenção | Durante a manutenção |
|---|---|---|
| Roteador A | Ativo | Fora de serviço |
| Roteador B | Em espera | Ativo |
| Gateway do cliente | VIP compartilhado | O mesmo VIP |
| Solicitação do cliente a um serviço remoto | Sucesso | Tempo de espera esgotado |

**Decisão.** A função mudou como esperado, mas o serviço ainda não voltou. Verifique a rota de saída do roteador B e o caminho de retorno. Mantenha o VIP no cliente e repita o pedido ao serviço depois do reparo.

### Decida qual rota é instalada e qual encaminha (objetivo 2.1)

Use os registros fornecidos de um roteador com os padrões da Cisco. Para `192.0.2.0/24`, OSPF oferece custo 30 com AD 110, e RIP oferece dois saltos com AD 120. Os dois próximos saltos são alcançáveis. A tabela instala OSPF porque os prefixos são idênticos e 110 é menor do que 120. Contagem de saltos e custo OSPF são medidas diferentes.

Uma rota estática padrão selecionada com AD 1 também está instalada. O tráfego para `192.0.2.40` segue a /24. Neste exemplo, o tráfego para `203.0.113.7` segue a rota padrão. Se OSPF desaparecer e a rota RIP continuar válida, o roteador instala a /24 de RIP e `192.0.2.40` continua correspondendo àquele prefixo. Registre prefixo, fonte, próximo salto e teste do serviço após a alteração. A decisão de encaminhamento não comprova que a aplicação responde.

## Próximos passos

Continue com [Gerenciamento de largura de banda e QoS (em inglês)](https://simeononsecurity.com/network-plus/bandwidth-management-qos-networkplus-certification-exam-guide/) ou volte ao [curso Network+](/network-plus-start/).

## Laboratório progressivo, etapa 06: roteamento

Amplie a [topologia compartilhada do curso](/network-plus-start/#laboratório-progressivo-n10-009) em uma cópia isolada do simulador. Salve a situação inicial como `06-before`.

**Monte e verifique.** Crie um diagrama, uma configuração, uma captura, um registro, um chamado ou um relatório de teste sobre correspondência de prefixo mais longo, origem de rotas, métricas, rotas estáticas e padrão, custo do OSPF, NAT, PAT, FHRP, VIP e subinterfaces. Vincule cada decisão a R1, R2, SW1, SW2, AP1, SRV1 ou a um dispositivo final. Registre o resultado esperado e o observado.

### Introdução da falha e recuperação

Adicione uma rota mais específica para um próximo salto incorreto. Registre as evidências de rota e trajeto e remova a rota.

### Entrega e critério de aprovação

Entregue **`06-routing-technologies-concepts.md`** com objetivo, nós afetados, risco, reversão, evidências do estado inicial, da falha, da recuperação e confirmação da limpeza.

**Aprovado.** O registro cobre todos os assuntos, comprova o diagnóstico e mostra a recuperação do serviço e a limpeza.

[Etapa anterior](/network-plus/network-services-connectivity-options-architecture/) | [Etapa seguinte (em inglês)](https://simeononsecurity.com/network-plus/ethernet-switching-vlans-port-configurations-security/)

### Procedimento repetível e exemplo preenchido

Use as subinterfaces e rotas do curso. Em R1, adicione OSPF com `router ospf 1`, `network 10.10.0.0 0.0.255.255 area 0` e `network 10.255.0.0 0.0.0.3 area 0`. Em R2, adicione `network 10.255.0.0 0.0.0.3 area 0` e `network 198.51.100.1 0.0.0.0 area 0`. Verifique com `show ip ospf neighbor` e `show ip route ospf`. O estado esperado do vizinho é `FULL`. R1 deve aprender `198.51.100.1/32` por OSPF. Use `show ip route <destination>` para o teste de prefixo mais longo. Adicione NAT/PAT apenas em R2 depois de definir as interfaces interna e externa. Use o registro de FHRP já fornecido, pois a topologia inicial tem apenas um gateway interno.

### Referência principal

- [Objetivos vigentes do N10-009, versão 6.0 (PDF)](https://lecbyo.files.cmp.optimizely.com/download/35a7403ab73211ef9dcda6f347fbf652)
