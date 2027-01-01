---
title: "CompTIA Network+ N10-009: ARP, NDP e conflitos de endereços IPv6"
date: 2023-07-10
toc: true
draft: false
description: "Compare associações ARP estáticas e de DHCP. Verifique a recuperação do IPv6 pela captura e pelo estado da interface."
genre:
- Tecnologia
- Redes
- Protocolos
- Certificação Network+
- Solução de Problemas
- Segurança de Rede
- IPv4
- IPv6
- Comunicação de Rede
- Resolução de Endereços
tags:
- ARP
- Protocolo de Resolução de Endereços
- Protocolo de Descoberta de Vizinhos
- NDP
- endereço IP
- endereço MAC
- comunicação de rede
- solução de problemas
- otimização de rede
- segurança de rede
- IPv4
- IPv6
- protocolos de rede
- resolução de endereços
- administradores de rede
- certificação CompTIA Network+
- dispositivos de rede
- cache ARP
- falsificação ARP
- mensagens NDP
- Anúncio de Roteador
- Solicitação de Vizinho
- Anúncio de Vizinho
- Solicitação de Roteador
- análise de tráfego de rede
- atualizações de firmware
- desempenho da rede
- conectividade de rede
- Resolvendo endereços IP em endereços MAC
- Explicando o Protocolo de Descoberta de Vizinhos
- Solução de problemas com ARP e NDP
- Protocolos de comunicação de rede
- Otimização do desempenho da rede
- Aprimoramento da segurança da rede
- Configuração de rede IPv6
- Limpando o cache ARP
- Detectando falsificação ARP
- Analisando o tráfego de rede
cover: /img/cover/A_symbolic_illustration_depicting_the_seamless.webp
coverAlt: Uma ilustração simbólica que representa a conexão perfeita entre os protocolos ARP e NDP.
coverCaption: 'Desbloqueie o Poder do ARP e NDP: Construindo Comunicação de Rede Confiável.'
lastmod: 2027-01-01
---

{{< section-alias "clique-aqui-para-retornar-à-página-do-curso-network-plus" >}}

[Clique Aqui para Retornar à Página do Curso Network Plus](/network-plus-start)

## Introdução

Em redes de computadores, o Protocolo de Resolução de Endereços (ARP) e o Protocolo de Descoberta de Vizinhos (NDP) desempenham papéis cruciais na resolução de endereços IP para endereços MAC e no gerenciamento da comunicação de rede. Compreender esses protocolos é essencial para administradores de rede e indivíduos que buscam a certificação CompTIA Network+. Este artigo oferece uma visão abrangente sobre ARP e NDP, suas funcionalidades e técnicas comuns de solução de problemas.

### Como o ARP Funciona: Entendendo o Protocolo de Resolução de Endereços

O **Protocolo de Resolução de Endereços (ARP)** desempenha um papel vital na comunicação local da rede, permitindo que dispositivos determinem o endereço MAC associado a um endereço IP específico. Vamos explorar como o ARP funciona e sua importância na conectividade da rede.

#### Processo de Resolução de Endereços

Quando um dispositivo precisa enviar dados para outro dispositivo na rede local, ele primeiro verifica seu **cache ARP** para encontrar o endereço MAC correspondente ao endereço IP de destino. Se o endereço MAC não estiver presente no cache, o dispositivo inicia uma **solicitação ARP**.

O pacote de solicitação ARP contém o endereço IP do destino pretendido. Esse pacote é transmitido em broadcast para todos os dispositivos na rede, solicitando o endereço MAC associado ao endereço IP especificado.

Quando o dispositivo com o endereço IP solicitado recebe a solicitação ARP, ele responde com um pacote de **resposta ARP**. Esse pacote de resposta contém o endereço MAC do dispositivo que respondeu. O dispositivo original então atualiza seu cache ARP com o endereço MAC recém-obtido.

#### Cache ARP

O cache ARP, também conhecido como tabela ARP, é um banco de dados local armazenado em um dispositivo. Ele mantém um registro dos mapeamentos de endereços IP para endereços MAC descobertos por meio de solicitações e respostas ARP. O cache ARP ajuda a otimizar o desempenho da rede ao reduzir a necessidade de solicitações ARP frequentes.

No entanto, as entradas no cache ARP têm um tempo de vida limitado e podem ser invalidadas se o dispositivo correspondente alterar seu endereço MAC ou ficar inacessível. Processos regulares de solicitação e atualização ARP garantem que o cache permaneça atualizado.

#### Falsificação ARP

**Falsificação ARP** é uma técnica maliciosa usada por atacantes para manipular tabelas ARP e interceptar o tráfego de rede. Na falsificação ARP, os atacantes enviam respostas ARP falsas com seu próprio endereço MAC, enganando dispositivos para associar seu endereço MAC a um endereço IP específico.

Ao redirecionar o tráfego de rede para seus próprios dispositivos, os atacantes podem espionar ou modificar a comunicação. Isso pode levar a várias ameaças de segurança, incluindo roubo de dados e acesso não autorizado.

Use a **inspeção dinâmica de ARP (DAI)** para verificar associações IPv4-MAC nas portas inspecionadas. Uma **lista de endereços MAC permitidos** admite endereços específicos. A verificação da associação também confere o endereço IPv4 declarado.

Para informações mais detalhadas e exemplos, você pode consultar a [documentação do Protocolo de Resolução de Endereços (ARP)](https://www.rfc-editor.org/rfc/rfc826) fornecida pelo Internet Engineering Task Force (IETF).

Entender como o ARP funciona é essencial para administradores e engenheiros de rede, permitindo que solucionem problemas de conectividade e implementem medidas de segurança apropriadas.

## Explicando o NDP em Redes IPv6

Em redes IPv6, o Protocolo de Descoberta de Vizinhos (NDP) é usado para realizar funções semelhantes ao ARP em redes IPv4. O NDP fornece resolução de endereços, descoberta de roteadores, detecção de indisponibilidade de vizinhos e detecção de endereços duplicados em redes IPv6.

### Como o NDP funciona {#como-o-arp-funciona-entendendo-as-funções-do-ndp}

O Protocolo de Descoberta de Vizinhos (NDP) é um componente crucial das redes IPv6, desempenhando funções semelhantes ao Protocolo de Resolução de Endereços (ARP) em redes IPv4. Neste artigo, exploraremos o funcionamento interno do NDP e suas funções principais, fornecendo explicações claras e exemplos.

#### Resolução de Endereços

A primeira função do NDP é a Resolução de Endereços, que envolve resolver endereços IPv6 para seus endereços de camada de enlace correspondentes (por exemplo, endereços MAC) na rede local. Esse processo é essencial para que os dispositivos se comuniquem entre si dentro da rede. Assim como o ARP no IPv4, o NDP permite que dispositivos encontrem o endereço MAC associado a um endereço IPv6 específico.

#### Descoberta de Roteadores

O NDP facilita a descoberta de roteadores na rede, permitindo que os dispositivos obtenham os endereços IPv6 e as capacidades de roteamento dos roteadores. Ao descobrir os roteadores, os dispositivos podem encaminhar efetivamente o tráfego IPv6 e garantir a conectividade adequada. Os roteadores desempenham um papel crucial no encaminhamento de pacotes entre redes, e o NDP auxilia na identificação e comunicação com eles.

#### Detecção de Indisponibilidade de Vizinhos (NUD)

A detecção de vizinhos inalcançáveis (NUD) verifica se o próximo salto IPv6 continua acessível durante o envio de tráfego. O avanço de um protocolo superior ou um anúncio de vizinho solicitado confirma o alcance. Na falta de confirmação, o remetente envia solicitações unicast ao vizinho. Após tentativas sem resposta, a entrada da cache deve ser removida. Um novo pacote pode provocar outra escolha do próximo salto, inclusive de outro roteador padrão elegível. [RFC 4861, seção 7.3.3](https://www.rfc-editor.org/rfc/rfc4861#section-7.3.3)

**Verifique o vizinho antes da rota.** PC-A tem uma rota IPv6 padrão válida e a entrada do gateway está em `STALE`. A confirmação anterior venceu. Envie um pacote de teste e procure avanço da camada superior ou solicitações e respostas. Se o gateway não responder às sondagens, verifique o enlace e os roteadores padrão aprovados antes de alterar as rotas.

#### Detecção de Endereço Duplicado (DAD)

Para evitar conflitos de endereço, o NDP utiliza a Detecção de Endereço Duplicado (DAD). Antes de atribuir um endereço IPv6 a um dispositivo, o DAD verifica se o endereço já está em uso na rede. O dispositivo envia uma mensagem de Solicitação de Vizinho para verificar endereços duplicados. Se um conflito for detectado, o dispositivo precisará selecionar um endereço IPv6 diferente para garantir a unicidade e evitar interrupções na rede.

Essas funções contribuem coletivamente para o funcionamento suave das redes IPv6, garantindo comunicação eficiente e roteamento adequado. Compreender como o NDP funciona e sua importância nos protocolos de rede é crucial para administradores e engenheiros de rede.

Para informações mais detalhadas e exemplos, você pode consultar a [Especificação do Protocolo de Descoberta de Vizinhos IPv6](https://www.rfc-editor.org/rfc/rfc4861) fornecida pelo Internet Engineering Task Force (IETF).

### Mensagens do NDP e SLAAC {#como-o-arp-funciona-entendendo-as-mensagens-do-ndp-e-o-slaac}

Para entender como o Protocolo de Resolução de Endereços (ARP) funciona em redes IPv4, é importante explorar as funções do Protocolo de Descoberta de Vizinhos (NDP) em redes IPv6. O NDP usa diferentes tipos de mensagens para executar suas funções, proporcionando comunicação eficiente na rede. Vamos aprofundar nos detalhes das mensagens do NDP e sua importância.

#### Mensagens do NDP

O NDP utiliza vários tipos de mensagens para realizar suas funções:

- **Solicitação de Vizinho (NS):** Quando um dispositivo precisa encontrar o endereço da camada de enlace de um vizinho, ele envia uma mensagem NS como uma solicitação. Essa mensagem solicita que o vizinho forneça seu endereço da camada de enlace.

- **Anúncio de Vizinho (NA):** Em resposta a uma mensagem NS, um dispositivo envia uma mensagem NA, que contém seu endereço da camada de enlace. A mensagem NA ajuda a completar o processo de resolução de endereço, permitindo que os dispositivos se comuniquem entre si.

- **Solicitação de Roteador (RS):** Para descobrir roteadores na rede, um dispositivo envia uma mensagem RS. Essa mensagem ajuda a identificar a presença de roteadores e permite comunicação adicional com eles.

- **Anúncio de Roteador (RA):** Roteadores enviam periodicamente mensagens RA para anunciar sua presença e fornecer informações de configuração da rede. Essas mensagens são cruciais para que os dispositivos obtenham detalhes necessários sobre a rede, como prefixos de rede e outros parâmetros de configuração.

#### NDP e Autoconfiguração de Endereço Sem Estado (SLAAC)

O NDP desempenha um papel vital no processo de Autoconfiguração de Endereço Sem Estado (SLAAC) em redes IPv6. O SLAAC permite que dispositivos gerem seus próprios endereços IPv6 com base nas informações de prefixo de rede obtidas das mensagens de Anúncio de Roteador. Ao aproveitar as mensagens de Anúncio de Roteador do NDP, os dispositivos podem configurar automaticamente suas interfaces de rede com endereços IPv6 apropriados.

Para informações mais aprofundadas sobre o Protocolo de Descoberta de Vizinhos e seu papel em redes IPv6, você pode consultar a [Especificação do Protocolo de Descoberta de Vizinhos IPv6](https://www.rfc-editor.org/rfc/rfc4861) fornecida pelo Internet Engineering Task Force (IETF).

Compreender os mecanismos do NDP e sua relação com o ARP em redes IPv4 é essencial para administradores e engenheiros de rede, permitindo garantir comunicação eficiente e segura na rede.

## Solução de Problemas com ARP e NDP

Ao trabalhar com **ARP** e **NDP**, administradores de rede podem encontrar diversos problemas que impactam a conectividade da rede. Aqui estão algumas técnicas comuns para solucionar esses problemas:

1. **Limpar o Cache ARP:** Se houver entradas incorretas ou desatualizadas no cache ARP, limpá-lo pode resolver problemas de conectividade. Isso pode ser feito usando o comando `arp` no [Windows](https://docs.microsoft.com/en-us/windows-server/administration/windows-commands/arp) ou o comando `arp -d` no [Linux](https://man7.org/linux/man-pages/man8/arp.8.html).

2. **Verificar Entradas da Tabela ARP:** Os administradores devem verificar se as entradas de endereço MAC na tabela ARP correspondem aos endereços IP corretos. Entradas incompatíveis podem ser corrigidas manualmente usando o comando `arp`.

3. **Detectar ARP Spoofing:** Para detectar ARP spoofing, administradores de rede podem usar ferramentas como **Arpwatch** ou **Wireshark** para monitorar o tráfego ARP e identificar quaisquer inconsistências ou mudanças inesperadas nos mapeamentos de endereços MAC.

4. **Resolver Problemas de Configuração do NDP:** Em redes IPv6, se os dispositivos não estiverem obtendo as informações corretas de configuração da rede a partir das mensagens de Anúncio de Roteador, os administradores devem verificar as configurações do NDP no roteador e garantir o intervalo adequado de anúncios e parâmetros de configuração.

5. **Analisar o Tráfego da Rede:** Ao solucionar problemas de ARP e NDP, analisar o tráfego da rede usando ferramentas de captura de pacotes como o **Wireshark** pode fornecer insights valiosos sobre a comunicação entre dispositivos. Isso pode ajudar a identificar anomalias ou erros nas mensagens ARP ou NDP.

6. **Atualizações de Firmware dos Dispositivos de Rede:** Manter os dispositivos de rede atualizados com o firmware mais recente pode ajudar a resolver problemas conhecidos ou vulnerabilidades relacionadas ao ARP e NDP. Verifique o site do fabricante para atualizações de firmware e siga o processo recomendado de atualização.

Lembre-se de que solucionar problemas de rede requer uma abordagem sistemática, incluindo coleta de informações, isolamento do problema e aplicação de soluções apropriadas com base na análise do problema.

Para mais informações sobre solução de problemas com ARP e NDP, consulte a documentação e os recursos fornecidos pelo sistema operacional ou fabricantes dos equipamentos de rede.

## Verifique o cache de vizinhos e os controles de rede

Confira interface, VLAN, prefixo e gateway antes do cache. Anote estado e MAC antes de limpar a entrada.

Windows

```powershell
arp -a
Get-NetNeighbor -AddressFamily IPv4
Get-NetNeighbor -AddressFamily IPv6
```

Linux

```shell
ip neigh show
ip -6 neigh show
ip -s neigh show
```

Siga esta ordem de diagnóstico antes de limpar a cache:

1. Confirme a interface, a VLAN, o endereço IP, o prefixo e o gateway predefinido.
2. Verifique o estado da entrada na cache. `REACHABLE`, `STALE`, `DELAY`, `PROBE`, `FAILED`, `INCOMPLETE` representam fases diferentes da resolução de vizinhos.
3. Capture o tráfego na ligação afetada. Procure um pedido ARP sem resposta, uma resposta inesperada ou anúncios IPv6 de um router não autorizado.
4. Compare o endereço MAC observado com a tabela de encaminhamento do switch e com o inventário de dispositivos esperado.
5. Registe a entrada desatualizada antes de a apagar e repita o teste. Limpar a cache primeiro elimina a prova.

`REACHABLE`, `STALE`, `DELAY`, `PROBE`, `FAILED`, `INCOMPLETE`

Compare o MAC com o inventário e a tabela do switch. Se a resolução falhar, procure uma solicitação sem resposta no enlace afetado.

DAI verifica ARP com os vínculos aplicáveis [Guia da Cisco sobre inspeção dinâmica de ARP](https://www.cisco.com/c/en/us/td/docs/switches/lan/catalyst9400/software/release/17-18/configuration_guide/sec/b_1718_sec_9400_cg/configuring_dynamic_arp_inspection.pdf). RA Guard filtra anúncios de roteador de acordo com a função da porta e o suporte do equipamento. Verifique cada controle. [RFC 6105](https://www.rfc-editor.org/rfc/rfc6105.html) [RFC 826](https://www.rfc-editor.org/rfc/rfc826) define a resolução de endereços IPv4. Confira os aspectos de segurança em [Descoberta de vizinhos no RFC 4861](https://www.rfc-editor.org/rfc/rfc4861). A aprovação nos dois testes, por si só, não comprova que o dispositivo é confiável.

## Conclusão: Entendendo ARP e NDP na Comunicação de Rede

Em conclusão, o **Protocolo de Resolução de Endereços (ARP)** e o **Protocolo de Descoberta de Vizinhos (NDP)** desempenham papéis cruciais na comunicação de rede e resolução de endereços. Ao entender como o ARP funciona, você pode solucionar problemas e otimizar a conectividade da rede.

O ARP é responsável por resolver endereços IP para endereços MAC em redes locais. Ele funciona enviando **pacotes de solicitação e resposta ARP** para **obter o endereço MAC associado** a um endereço IP específico. O **cache ARP**, ou **tabela ARP**, armazena esses mapeamentos para **otimizar o desempenho da rede**.

De forma semelhante, **o NDP realiza funções similares em redes IPv6**. Ele resolve endereços IPv6 para endereços da camada de enlace e facilita a descoberta de roteadores, detecção de vizinhos inacessíveis e detecção de endereços duplicados.

Ao implementar medidas de segurança como inspeção ARP e filtragem de endereços MAC, você pode mitigar os riscos associados ao ARP spoofing, uma técnica maliciosa usada para interceptar o tráfego de rede.

Compreender esses protocolos é essencial para administradores de rede e indivíduos que se preparam para exames de certificação em redes. Aplicando o conhecimento adquirido neste artigo, você pode solucionar eficazmente problemas comuns de rede e garantir desempenho e segurança ideais.

Para informações e exemplos mais detalhados, você pode consultar a [documentação do Protocolo de Resolução de Endereços (ARP)](https://www.rfc-editor.org/rfc/rfc826) fornecida pelo Internet Engineering Task Force (IETF) e a especificação do [Protocolo de Descoberta de Vizinhos IPv6](https://www.rfc-editor.org/rfc/rfc4861).

## Referências

- [Protocolo de Resolução de Endereços (ARP)](https://www.rfc-editor.org/rfc/rfc826)
- [Descoberta de Vizinhos para IP Versão 6 (IPv6)](https://www.rfc-editor.org/rfc/rfc4861)
- [Autoconfiguração de Endereço Stateless IPv6](https://www.rfc-editor.org/rfc/rfc4862)
- [Arpwatch](https://github.com/Arpwatch/arpwatch)
- [Wireshark](https://www.wireshark.org/)
- [Exame de Certificação CompTIA Network+](https://www.comptia.org/certifications/network)
- [Objetivos atuais do exame CompTIA Network+ N10-009, versão 6.0 (PDF)](https://lecbyo.files.cmp.optimizely.com/download/35a7403ab73211ef9dcda6f347fbf652)

## Próximos passos {#next-steps}

Continue com [Padrões e tecnologias sem fio](/network-plus/network-plus-course-wireless-standards-technologies/) e volte ao [curso Network+](/network-plus-start/).

## Laboratório progressivo, etapa 08: ARP e NDP

Abra a [topologia compartilhada](/network-plus-start/#laboratório-progressivo-n10-009) em uma cópia isolada do simulador. Salve `08-before`.

**Objetivo e tarefas.** Limpe os caches relevantes. Capture pedido e resposta ARP, solicitações e anúncios de roteador e de vizinho, e DAD. Registre os estados dos vizinhos. Documente o pré-requisito de DHCP snooping para DAI e as funções de porta e os limites do RA Guard.

### Evidências esperadas

Salve a saída do cache de vizinhos e a captura de pacotes antes da falha e após a recuperação. Compare a interface e os endereços IP e MAC da entrada com a resposta capturada. Se o simulador omitir um evento, registre o comportamento esperado separadamente das observações.

### Verifique evidências de ARP para endereços DHCP e estáticos {#compare-dai-binding-evidence}

Em uma VLAN Catalyst com `DAI`, dois dispositivos enviam ARP por portas de acesso inspecionadas. O IPv4 e o MAC do notebook correspondem à associação registrada pela inspeção DHCP. A impressora com IP fixo não tem associação DHCP nem `ACL` ARP aplicável. O registro mostra que o notebook passa na verificação e que o switch descarta o ARP da impressora.

Compare a impressora com o inventário aprovado e com a associação estática na `ACL` ARP aplicada. Após uma mudança aprovada, verifique os dois dispositivos novamente e confirme que um endereço divergente continua sendo rejeitado. Registre a origem da associação e a decisão de cada verificação. [Guia da Cisco sobre inspeção dinâmica de ARP](https://www.cisco.com/c/en/us/td/docs/switches/lan/catalyst9400/software/release/17-18/configuration_guide/sec/b_1718_sec_9400_cg/configuring_dynamic_arp_inspection.pdf)

### Falha e recuperação

Atribua um endereço IPv6 duplicado. Guarde a evidência de DAD, remova o endereço duplicado e limpe as entradas antigas. Confirme a recuperação da comunicação.

### Verifique um conflito de endereços IPv6 com dois registros {#verify-ipv6-address-conflict}

Use os registros fornecidos. No início, o endereço do host é provisório. Em seguida, a captura mostra um anúncio de vizinho de um segundo host para o mesmo endereço de destino. O primeiro host registra a duplicidade e deixa o endereço indisponível para uso.

O registro de recuperação mostra que o host usa seu endereço autorizado após concluir a detecção de endereços duplicados (DAD). Um ping a partir desse endereço para outro dispositivo na mesma VLAN tem sucesso. Uma captura sem resposta, por si só, não comprova a recuperação. No relatório, indique a coincidência do endereço de destino, o resultado da verificação do endereço local e o novo teste na mesma VLAN. [Procedimento DAD na seção 5.4 da RFC 4862](https://www.rfc-editor.org/rfc/rfc4862#section-5.4)

### Entrega e critério de aprovação

Entregue **`08-arp-ndp-capture.md`** com objetivo, nós, risco, reversão, evidências iniciais, da falha e da recuperação e confirmação da limpeza.

**Aprovado:** Distinga resolução de endereços, alcance de vizinhos, descoberta de roteadores e escolha de rotas.

[Etapa anterior (em inglês)](https://simeononsecurity.com/network-plus/ethernet-switching-vlans-port-configurations-security/) | [Etapa seguinte](/network-plus/network-plus-course-wireless-standards-technologies/)

### Procedimento repetível

No **modo de simulação**, filtre ARP e ICMPv6 no enlace PC-A–SW1. Execute `arp -d` e `ping 10.10.10.1` em PC-A. Registre o pedido em difusão e a resposta unicast. Confira `show ipv6 neighbors` em R1. Use `2001:db8:10::10/64` para PC-A e `2001:db8:10::1/64` para R1. Se o simulador omitir DAD, anote separadamente a sequência prevista: origem `::`, multicast do nó solicitado, solicitação de vizinho e ausência de anúncio para um endereço livre.

### Referências principais

- [Objetivos do exame CompTIA Network+ N10-009](https://comptiacdn.azureedge.net/webcontent/docs/default-source/exam-objectives/comptia-network-n10-009-exam-objectives-%284-0%29-%281%29.pdf?sfvrsn=f31cc6c4_4)
- [Objetivos vigentes do N10-009, versão 6.0 (PDF)](https://lecbyo.files.cmp.optimizely.com/download/35a7403ab73211ef9dcda6f347fbf652)
- [RFC 4861](https://www.rfc-editor.org/rfc/rfc4861)
