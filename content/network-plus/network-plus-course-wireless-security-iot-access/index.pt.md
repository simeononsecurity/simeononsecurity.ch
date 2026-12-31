---
title: "CompTIA Network+ N10-009: segurança de redes sem fio e acesso de dispositivos IoT"
date: 2023-07-24
lastmod: 2026-12-31
toc: true
draft: false
description: "Estude WPA2, WPA3, PSK e 802.1X para Network+ N10-009. Provoque uma falha controlada e registre a recuperação em laboratório."
genre: ["CompTIA Network+", "N10-009", "Redes de computadores", "Curso de certificação"]
tags: ["CompTIA Network+", "N10-009", "segurança sem fio", "laboratório de redes", "solução de problemas de rede", "preparação para a prova"]
cover: "/img/cover/A_cartoon_illustration_of_a_lock_securing_a_wi.webp"
coverAlt: "Ilustração de um cadeado protegendo uma conexão de rede sem fio."
coverCaption: "Proteja redes sem fio e limite o acesso de dispositivos IoT"
---

[Voltar ao curso Network+](/network-plus-start)

Redes sem fio conectam computadores, celulares e dispositivos da Internet das Coisas (IoT). A **segurança sem fio** depende de como a rede verifica identidades, limita a cobertura e separa os acessos. Esta lição apresenta medidas para proteger redes Wi-Fi e controlar o acesso de dispositivos IoT.

## Aplicar filtragem MAC e posicionar antenas

**A filtragem MAC** permite ou recusa conexões com base em uma lista de endereços. A lista ajuda a manter o inventário e aplicar regras básicas de acesso. Um endereço MAC observável pode ser imitado. Para redes pessoais, use WPA3 ou WPA2 com uma senha longa e robusta. Para usuários gerenciados, use autenticação corporativa. Defina o posicionamento das antenas de acordo com a cobertura desejada e verifique a autenticação separadamente. Consulte a [Orientações de segurança da Wi-Fi Alliance](https://www.wi-fi.org/beacon/the-beacon/whats-new-in-wi-fi-security).

Planeje a posição das antenas de acordo com os obstáculos e a área que precisa de cobertura. Meça o sinal nos limites dessa área e verifique a autenticação separadamente.

## Ajustar a potência de transmissão

A potência alta demais estende o sinal para além da área desejada e torna a rede acessível de locais indesejados. Uma potência baixa demais reduz a cobertura e pode prejudicar a qualidade da conexão.

Faça um **levantamento de cobertura no local** antes de ajustar a potência. Identifique as áreas que precisam de sinal, meça a cobertura e escolha uma potência adequada à área prevista e à demanda da rede.

## Isolar clientes sem fio e a rede de convidados

O isolamento de clientes limita a comunicação direta entre dispositivos conectados ao mesmo ponto de acesso ou segmento. Ele reduz algumas possibilidades de ataque entre clientes. Confirme onde o isolamento se aplica e teste se os dispositivos ainda alcançam gateways compartilhados ou outros segmentos.

Uma rede de convidados isolada dá aos visitantes acesso à Internet e separa os recursos internos. Verifique os serviços alcançáveis a partir dessa rede para limitar o acesso dos visitantes ao que foi autorizado.

## Entender as chaves pré-compartilhadas e o EAP

Uma **chave pré-compartilhada** (PSK) é um segredo comum ao ponto de acesso e aos clientes. Em redes pessoais, é comum configurar a mesma senha em todos os dispositivos autorizados. **EAP** é o protocolo de autenticação extensível que oferece suporte a diferentes formas de verificar identidades.

O EAP fornece uma estrutura para métodos como EAP-TLS, EAP-TTLS e PEAP. A escolha de um método compatível e sua configuração correta ajudam a verificar as identidades e a proteger as informações de autenticação.

## Aplicar limites geográficos e avaliar portais cativos

O geofencing define uma fronteira virtual e restringe o acesso com base na localização dos dispositivos. Esse recurso atende a políticas que permitem conexões apenas dentro de uma área física determinada.

Um portal cativo apresenta uma página de login, pagamento ou aceitação de termos antes de liberar acesso mais amplo. A aceitação de termos deixa a identidade do usuário sem verificação. Combine o portal com autenticação Wi-Fi adequada, segmentação de rede e limites de acesso para convidados.

## Proteger dispositivos IoT e limitar seu acesso

Dispositivos IoT frequentemente têm capacidade de processamento limitada e poucos recursos de segurança integrados. Limite o acesso de cada aparelho às comunicações necessárias para sua função.

Aplique estas medidas aos dispositivos IoT:

1. **Credenciais individuais**: configure um nome de usuário e uma senha próprios para cada dispositivo.
2. **Atualizações de firmware**: instale atualizações regularmente para corrigir vulnerabilidades.
3. **Segmentação de rede**: separe dispositivos IoT dos recursos críticos para limitar o impacto de um incidente.
4. **Regras de firewall**: permita apenas o tráfego de entrada e saída necessário à função do dispositivo.

Essas medidas reduzem o acesso indevido aos dispositivos IoT e limitam o alcance de incidentes em outros segmentos.

______

Avalie em conjunto a **filtragem MAC**, a potência de transmissão, o isolamento de clientes e convidados e os métodos de PSK e EAP. Considere as necessidades de proteção dos dispositivos ao configurar um portal cativo ou limites geográficos. Siga os **regulamentos aplicáveis**, como as regras da **Federal Communications Commission (FCC)** nos Estados Unidos.

Revise regularmente as configurações de Wi-Fi e IoT. Atualize os equipamentos e as políticas quando a tecnologia ou as necessidades de acesso mudarem.

## Referências

- [NIST SP 800-48 Rev. 1 (retirada, referência histórica)](https://csrc.nist.gov/publications/detail/sp/800-48/rev-1/final)
- [Exame de certificação CompTIA Network+](https://www.comptia.org/certifications/network)

## Objetivos da prova sobre ameaças e acesso sem fio

Uma rede falsa do tipo gêmeo malicioso imita uma rede sem fio confiável para atrair clientes. Um ponto de acesso não autorizado está conectado ao ambiente gerenciado ou funciona nas proximidades. Uma rede de convidados separa o acesso dos visitantes dos recursos da equipe. Um portal cativo organiza as etapas de acesso. Configure a criptografia e a verificação de identidades separadamente. Para dispositivos pessoais (BYOD), defina como cadastrar e retirar equipamentos e quais acessos conceder. Libere para os dispositivos IoT apenas as rotas e os serviços necessários à sua função.

Reconheça os ataques comuns pelos efeitos. A saturação da tabela MAC de um switch altera o encaminhamento. Uma falsificação ARP associa dados incorretos entre as camadas 3 e 2. Uma falsificação DNS altera o resultado da resolução de nomes. A engenharia social tenta convencer uma pessoa a divulgar uma credencial ou aprovar uma conexão. Compare as evidências do switch, do DHCP, do ARP, do DNS, da autenticação e do controlador Wi-Fi antes de atribuir uma causa. Segmentação, acesso autenticado, administração protegida e alertas reduzem a exposição. Defina um teste e uma pessoa responsável por cada medida.

### Classificar relatos de incidentes pelo impacto (objetivo 4.2)

Escolha uma resposta para cada relato fictício. Trate cada explicação como hipótese até reunir evidências que a sustentem.

| Relato | Impacto e primeira verificação defensiva |
|---|---|
| O serviço para de responder durante um pico de requisições. | Uma **negação de serviço (DoS)** reduz a disponibilidade. Um ataque distribuído (DDoS) envolve várias fontes. Compare o tráfego a montante, a carga do servidor e a demanda esperada antes de classificar o pico como ataque. |
| Vários usuários recebem um alerta inesperado sobre o certificado depois de entrar no Wi-Fi. | Um **ataque de interposição** ameaça a confidencialidade ou a integridade se um intermediário observar ou alterar tráfego. Interrompa as sessões afetadas. Verifique o certificado esperado, o inventário de pontos de acesso gerenciados e as alterações autorizadas no proxy. |
| Um resolvedor retorna um endereço inesperado para vários clientes. | A **falsificação de DNS** fornece uma resposta incorreta. O **envenenamento de cache** mantém dados incorretos no cache e afeta consultas posteriores. Compare registros de fontes autoritativas confiáveis, os tempos de vida (TTL) e os registros do resolvedor. |
| Um alerta no dispositivo aparece após uma mensagem de login enganosa. | O **phishing** pressiona a pessoa a revelar informações ou autorizar uma ação. **Software malicioso** executa ações nocivas. Preserve a mensagem e as evidências no dispositivo, siga o procedimento de contenção e procure os mesmos sintomas em outros equipamentos. |
| Um visitante passa por uma porta controlada atrás de um funcionário, sem apresentar crachá. | A **entrada por acompanhamento** contorna a verificação individual. Avise a equipe de segurança física e preserve os registros de acesso. |

### Distinguir duas falhas na atribuição de endereços (objetivo 4.2)

Um **servidor DHCP não autorizado** distribui concessões fora da gestão prevista. Um cliente pode obter um endereço funcional, mas receber um gateway ou resolvedor inesperado. Confira a origem e as opções da concessão no inventário de servidores DHCP autorizados. Preserve o registro e encaminhe a divergência à equipe responsável. Quando a faixa de endereços está esgotada, o servidor legítimo fica sem endereços livres para novos clientes. Verifique a quantidade disponível antes de atribuir a interrupção a um serviço não autorizado.

### Identificar uma hipótese incorreta de encaminhamento (objetivo 4.2)

Quando ocorre **saturação da tabela MAC**, um switch pode deixar de aprender novos endereços de destino. O tráfego unicast de destino desconhecido pode então chegar a outras portas da mesma VLAN, de acordo com as regras do switch. O **envenenamento ARP** produz uma associação de vizinhança incorreta em um dispositivo. Compare os eventos de aprendizado no switch com a entrada do gateway no dispositivo afetado. Uma associação incorreta pode causar desvio de tráfego ou perda de conectividade. Verifique os registros de comutação autorizada antes de encaminhar o incidente.

## Próximos passos

Continue com [métodos de detecção e prevenção (em inglês)](https://simeononsecurity.com/network-plus/network-plus-course-detection-prevention-methods/) ou volte ao [curso Network+](/network-plus-start/).

## Etapa 10 do laboratório progressivo: segurança sem fio

Esta etapa amplia a [topologia compartilhada do curso](/network-plus-start/#laboratório-progressivo-n10-009). Trabalhe em uma cópia isolada do simulador. Salve o estado inicial como `10-before`.

**Criar e verificar:** produza um diagrama, configuração, captura, registro, chamado ou teste que cubra WPA2, WPA3, PSK, 802.1X, certificados EAP, quadros protegidos, segmentação de convidados e IoT, isolamento e rotação de chaves. Vincule cada escolha a R1, R2, SW1, SW2, AP1, SRV1 ou a um dispositivo na topologia compartilhada. Registre os resultados esperados e observados.

### Provocar a falha e recuperar o serviço

Coloque IOT1 na VLAN da equipe ou use uma chave de teste fraca. Restaure a segmentação e remova a credencial de teste.

### Entrega e critério de aprovação

Entregue **`10-network-plus-course-wireless-security-iot-access.md`** com a finalidade, os nós afetados, o risco e o procedimento de reversão. Inclua evidências do estado inicial, da falha, da recuperação e da limpeza.

**Aprovação:** o arquivo aborda todos os temas pedidos, sustenta o diagnóstico com evidências, comprova o restabelecimento do serviço e confirma a limpeza.

[Etapa anterior (em inglês)](https://simeononsecurity.com/network-plus/network-plus-course-wireless-standards-technologies/) | [Etapa seguinte (em inglês)](https://simeononsecurity.com/network-plus/network-plus-course-cellular-technologies-wireless-communication/)

### Roteiro reproduzível e exemplo preenchido

Use AP1 e AP2 para segmentar a rede com WPA2-PSK. Teste o acesso de LAP1 a SRV1 e de IOT1 ao serviço DNS necessário. Bloqueie os demais destinos de IoT por meio de uma ACL em R1. Registre um fluxo permitido e outro bloqueado. Os pontos de acesso integrados do Packet Tracer não reproduzem uma cadeia completa de certificados EAP corporativos. Use este exemplo de resultado esperado: `identity device01, server certificate valid, EAP success, VLAN 10, RADIUS Access-Accept`. Identifique o exemplo como um registro fornecido.

### Referência principal

- [Objetivos do exame CompTIA Network+ N10-009](https://comptiacdn.azureedge.net/webcontent/docs/default-source/exam-objectives/comptia-network-n10-009-exam-objectives-%284-0%29-%281%29.pdf?sfvrsn=f31cc6c4_4)
- [Objetivos atuais do N10-009, versão 6.0 (PDF)](https://lecbyo.files.cmp.optimizely.com/download/35a7403ab73211ef9dcda6f347fbf652)
