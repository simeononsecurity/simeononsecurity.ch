---
title: "CompTIA Network+ N10-009: DHCP, diagnóstico DNS e hora segura"
date: 2023-07-04
lastmod: 2027-01-02
toc: true
draft: false
description: "Diagnostique falhas de concessão DHCP e respostas DNS negativas em cache. Verifique DNSSEC e fontes de tempo com NTS."
genre: ["CompTIA Network+", "N10-009", "Redes de computadores", "Curso de certificação"]
tags: ["CompTIA Network+", "N10-009", "Serviços de rede", "Laboratório de redes", "Diagnóstico de redes", "Preparação para a prova"]
cover: "/img/cover/A_cartoon_illustration_showcasing_various_networks.webp"
coverAlt: "Ilustração de componentes de rede e opções de conexão com a nuvem."
coverCaption: "Serviços de rede e conexões com a nuvem"
---

[Volte ao curso Network+](/network-plus-start)

## Introdução

Para que os clientes acessem serviços, a rede atribui endereços, resolve nomes e mantém os relógios sincronizados. Aprenda como DHCP, DNS e NTP funcionam em empresas, centros de dados e conexões com a nuvem.

## DHCP na configuração de rede

{{< youtube id="e6-TaH5bkjo" >}}

O **Protocolo de Configuração Dinâmica de Hosts (DHCP)** atribui endereços IP e opções de rede a dispositivos. A configuração automática reduz o trabalho manual, especialmente em redes grandes.

### Escopo e faixas de exclusão

Um escopo DHCP estabelece a faixa de endereços que o servidor pode atribuir em uma sub-rede. Uma exclusão retira endereços da distribuição dinâmica.

### Reserva e atribuição dinâmica

Uma reserva DHCP associa um endereço à identidade de um cliente, como uma impressora que ainda solicita uma concessão. Uma exclusão retira um endereço do conjunto dinâmico para um aparelho com configuração separada. Verifique se a concessão corresponde à reserva.

Na atribuição dinâmica, o servidor escolhe um endereço disponível no escopo quando um dispositivo solicita acesso. Esse método serve a dispositivos que não precisam de um endereço fixo.

### Tempo de concessão e opções do escopo

O endereço recebido do servidor vale por um período chamado tempo de concessão. Ajuste esse tempo ao ambiente. As opções de escopo informam parâmetros como endereços de servidores DNS e gateways padrão.

### Retransmissor DHCP, endereço auxiliar e encaminhamento UDP

Um retransmissor DHCP encaminha mensagens entre clientes e servidores em sub-redes diferentes. Em um cenário IPv4 básico, o servidor usa o endereço de gateway do retransmissor, `giaddr`, para reconhecer a sub-rede do cliente e escolher a faixa. Confira o endereço recebido e o escopo selecionado para distinguir um retransmissor ou escopo incorreto de um servidor sem endereços livres. [RFC 2131, seção 4.3.1](https://www.rfc-editor.org/rfc/rfc2131#section-4.3.1)

## DNS e a resolução de nomes em endereços IP

{{< youtube id="mpQZVYPuDGU" >}}

O **Sistema de Nomes de Domínio (DNS)** permite localizar serviços a partir de nomes legíveis e descobrir os endereços correspondentes na Internet e em redes internas.

### Tipos de registros DNS e hierarquia dos domínios {#tipos-de-registros-e-hierarquia-global}

Cada tipo de registro representa um dado diferente.

- **Endereço (A)**: Associa um nome de domínio a um endereço IPv4.
- **AAAA**: Associa um nome de domínio a um endereço IPv6.
- **Nome canônico (CNAME)**: Define um alias para outro nome.
- **Servidor de correio (MX)**: Indica o servidor que recebe mensagens pelo domínio.
- **Início de autoridade (SOA)**: Contém dados administrativos de uma zona DNS.
- **Ponteiro (PTR)**: Associa um endereço a um nome em uma consulta reversa.
- **Texto (TXT)**: Guarda dados de texto associados a um nome.
- **Serviço (SRV)**: Informa onde um determinado serviço está disponível.
- **Servidor de nomes (NS)**: Identifica os servidores autoritativos do domínio.

Os servidores raiz têm autoridade sobre a zona raiz e encaminham referências aos servidores de domínios de primeiro nível, como .com e .org. Esses servidores indicam os servidores dos domínios delegados.

### DNS interno e externo e transferências de zona

O DNS interno resolve nomes em uma rede privada. O DNS externo publica respostas para domínios acessíveis publicamente.

Uma transferência de zona replica registros entre servidores autoritativos para que forneçam dados consistentes e atualizados.

### Cache DNS e tempo de vida (TTL)

O cache DNS armazena respostas recentes e reduz consultas repetidas. O TTL determina até quando as respostas no cache comum podem ser reutilizadas. Após uma mudança, o cliente ainda pode receber a resposta antiga até o TTL expirar. Verifique as respostas autoritativas separadamente do cache do resolvedor.

### DNS reverso e resolução recursiva

A consulta reversa procura um nome associado a um endereço IP. Na resolução recursiva, o cliente pede uma resposta completa para o resolvedor. O resolvedor consulta o cache ou segue as referências na hierarquia DNS.

## NTP e a sincronização de relógios

O **Protocolo de Tempo de Rede (NTP)** sincroniza relógios de aparelhos e serviços. A precisão de horário é importante para autenticação, registros e coordenação de sistemas.

### Estrato e fontes de tempo

O estrato do NTP descreve a distância na hierarquia de sincronização. Um servidor primário de estrato 1 se conecta a um relógio de referência, como um receptor GNSS. Um servidor sincronizado via NTP anuncia seu estrato como uma unidade acima da fonte de tempo. O estrato não mede o erro atual do relógio. Confira também desvio, atraso e estado da fonte. [Especificação do NTPv4](https://www.rfc-editor.org/rfc/rfc5905)

### Clientes e servidores

Os clientes consultam os servidores NTP para comparar horários. Servidores mantêm uma referência e fornecem dados para os clientes ajustarem seus relógios.

### Verifique uma fonte de tempo autenticada {#verify-authenticated-time-source}

Use os registros fornecidos. A política do local exige uma amostra autenticada com Network Time Security (NTS) e um desvio absoluto do relógio de no máximo 10 ms. A fonte A informa desvio de 2 ms. O estabelecimento de chaves de NTS foi concluído com sucesso, mas a amostra mais recente não tem autenticação NTS verificada. A fonte B informa desvio de 8 ms e uma amostra de tempo autenticada válida.

Escolha a fonte B. Ambos os desvios respeitam o limite, mas apenas B atende aos dois critérios. A troca de chaves prepara o cliente para NTS. O cliente ainda precisa verificar a autenticação da amostra NTP que usa.

No novo teste, registre a fonte selecionada, o desvio observado e o resultado de autenticação da mesma amostra. Se faltar algum registro, deixe a fonte de tempo sem verificação. [Especificação de Network Time Security](https://www.rfc-editor.org/rfc/rfc8915)

Após uma interrupção do enlace, a última amostra autenticada de B é anterior à falha. A mais recente indica desvio de 4 ms, sem resultado de autenticação verificado. Mantenha B como não verificada até que uma nova amostra autenticada atenda ao limite de 10 ms. Registre o horário, o desvio e o resultado de autenticação da mesma amostra.

## Arquitetura de redes corporativas e centros de dados

{{< youtube id="23H0nA-_4YE" >}}

Organizações distribuem funções e enlaces para que a rede cresça e suporte falhas. Dois projetos comuns são a arquitetura de três camadas e a arquitetura de folhas e espinhas.

### Arquitetura de três camadas

A arquitetura divide as funções em três camadas.

1. **Núcleo**: Fornece conexões rápidas entre partes da rede e serve como espinha dorsal para o tráfego.
2. **Distribuição ou agregação**: Agrega conexões dos comutadores de acesso e aplica políticas, filtros e controles de segurança.
3. **Acesso ou borda**: Conecta dispositivos finais, como computadores e telefones IP.

A divisão facilita a expansão, limita o alcance de falhas e permite segmentar os serviços.

### Rede definida por software

A rede definida por software (SDN) separa o plano de controle, que toma decisões, do plano de dados, que encaminha pacotes. Os componentes comuns são:

1. **Aplicação**: Aplicações e serviços de rede interagem com o controlador SDN.
2. **Controle**: O controlador gerencia políticas e a configuração da rede.
3. **Infraestrutura**: Comutadores e roteadores encaminham pacotes conforme as instruções de controle.
4. **Gerenciamento**: O plano de gerenciamento cuida de monitoramento, provisionamento e segurança.

Uma SDN permite programar e gerenciar políticas de forma centralizada para atender a novos requisitos.

### Arquitetura de folhas e espinhas

A arquitetura de folhas e espinhas oferece múltiplos caminhos de alta capacidade em centros de dados.

- **Controle definido por software**: A rede pode usar um controlador para gerenciar políticas. A topologia descreve como os comutadores se conectam.
- **Comutador no topo do rack**: Um comutador folha geralmente conecta servidores e outros aparelhos de um rack.
- **Espinha dorsal**: Os comutadores de espinha conectam todas as folhas.
- **Fluxos de tráfego**: O tráfego norte-sul vai entre o centro de dados e redes externas. O tráfego leste-oeste ocorre entre servidores internos.

O desenho facilita a expansão da rede e oferece caminhos alternativos em caso de falha.

## Conceitos de nuvem e opções de conexão

Serviços de nuvem permitem executar aplicações e armazenar dados fora do ambiente local. Escolha a conectividade conforme a origem do tráfego e as necessidades de desempenho e segurança.

### Filial, centro de dados próprio e hospedagem de equipamentos em terceiros {#filial-centro-de-dados-próprio-e-colocation}

{{< youtube id="-V2NJCS6qSE" >}}

Para planejar a conexão com a nuvem, identifique onde as aplicações rodam e quem opera a infraestrutura.

- **Filial**: Pode usar um serviço de operadora ou uma VPN sobre uma conexão disponível. Escolha transporte e criptografia separadamente.
- **Centro de dados próprio**: Um enlace direto para a nuvem oferece um caminho privado. Verifique a criptografia explicitamente. O AWS Direct Connect, por exemplo, não criptografa o tráfego em trânsito por padrão. [Criptografia no AWS Direct Connect](https://docs.aws.amazon.com/directconnect/latest/UserGuide/encryption-in-transit.html)
- **Colocation**: Quem instala equipamentos em um centro de dados de terceiros pode usar as conexões do local, como um enlace direto com o provedor de nuvem.

Avalie o desenho, a segurança e o desempenho de cada opção.

### Redes de armazenamento

{{< youtube id="prkPpAPm4lA" >}}

Redes de armazenamento (SAN) conectam servidores a dispositivos de armazenamento dedicados. Alguns transportes possíveis são:

- **Fibre Channel sobre Ethernet (FCoE)**: Transporta quadros Fibre Channel por uma rede Ethernet preparada para armazenamento.
- **Fibre Channel**: Fornece transporte especializado de alta velocidade entre servidores e armazenamento.
- **Interface SCSI para Internet (iSCSI)**: Permite acesso a armazenamento em bloco por redes IP.

Uma SAN fornece acesso a blocos com largura de banda e latência adequadas às aplicações.

## Revisão

DHCP atribui configuração, DNS resolve nomes e NTP sincroniza relógios. Compare três camadas com folhas e espinhas conforme a escala, o isolamento e a direção do tráfego. Ao conectar a rede à nuvem, verifique o caminho e a proteção exigida pelos dados.

## Referências

- [DHCPv4 (RFC 2131)](https://www.ietf.org/rfc/rfc2131.txt)
- [DNS (RFC 1035)](https://www.ietf.org/rfc/rfc1035.txt)
- [NTPv4 (RFC 5905)](https://www.rfc-editor.org/rfc/rfc5905)
- [Segurança de tempo da rede (RFC 8915)](https://www.rfc-editor.org/rfc/rfc8915)
- [Conceitos de nuvem da AWS](https://aws.amazon.com/what-is-cloud-computing/)
- [Objetivo 3.4 do N10-009, configuração de serviços de rede (versão 6.0, PDF)](https://lecbyo.files.cmp.optimizely.com/download/35a7403ab73211ef9dcda6f347fbf652)

## Objetivos da prova sobre serviços IPv6 e caminhos de administração

Hosts IPv6 formam endereços por autoconfiguração sem estado (SLAAC) a partir de anúncios de roteador. O DHCPv6 também fornece configurações ou endereços conforme o projeto. O DNSSEC valida origem e integridade de dados DNS. DNS sobre HTTPS e DNS sobre TLS criptografam o tráfego do cliente ao resolvedor. A validação DNSSEC verifica os dados assinados. NTP sincroniza relógios. O protocolo de tempo de precisão (PTP) proporciona maior precisão em redes compatíveis e o protocolo de segurança de tempo da rede (NTS) autentica trocas NTP. Escolha fonte e proteção conforme as exigências de precisão e confiança.

Uma VPN entre sites liga redes. Uma VPN entre cliente e site conecta um usuário remoto. Um portal sem cliente intermedeia acesso pelo navegador. No túnel dividido, alguns destinos usam a VPN e outros usam a conexão local. No túnel completo, o tráfego roteado do cliente passa pelo gateway da VPN. Registre rotas, DNS e controles de cada modelo.

A administração usa SSH, interface gráfica, API ou console. Um servidor de acesso intermediário cria um ponto de entrada controlado. A administração na mesma banda usa a rede de produção. A administração fora de banda usa um caminho distinto, com seus próprios controles e monitoramento. Registre os usuários autorizados e onde as conexões ficam registradas.

## Diferencie substituições locais das respostas do DNS (objetivo 3.4)

Um computador abre uma cópia antiga de um site, enquanto outro chega ao servidor novo. Ambos recebem a resposta esperada ao consultar diretamente o mesmo resolvedor. **Compare o endereço usado por cada aplicação com a resposta do resolvedor.**

O arquivo hosts associa localmente nomes e endereços. Dependendo do sistema e do aplicativo, a associação local pode ter preferência sobre DNS. Verifique o arquivo, a ordem de resolução e o cache do aplicativo. Uma consulta DNS direta evita parte desse caminho.

Em um exercício no papel, dê a PC-A uma entrada antiga para `app.lab.example` no arquivo hosts e a SRV1 o registro DNS atual. Explique como alterar o registro compartilhado afetaria os outros clientes. Após uma correção autorizada na entrada local, verifique o endereço resolvido e o conteúdo do site.

### Resolva uma resposta desatualizada do DNS (objetivo 3.4)

Use este exercício após uma mudança planejada de servidor. O **primário** mantém a zona atualizada. Um **secundário** recebe uma cópia por transferência de zona. Os dois respondem com autoridade pela zona. Um **resolvedor recursivo** segue referências ou retorna uma resposta em cache para o cliente.

| Origem da consulta | Serial da zona | Resposta para o serviço |
|---|---|---|
| Primário | 42 | Endereço novo |
| Secundário | 41 | Endereço antigo |
| Resolvedor recursivo, resposta não autoritativa | Não exibido | Endereço antigo, faltam 90 segundos de TTL |

**Primeira verificação.** Investigue a replicação para o servidor secundário. Limpar o cache do cliente ainda deixa um servidor autoritativo com dados antigos. Quando os seriais coincidirem, consulte os dois servidores autoritativos e repita a consulta ao resolvedor após o TTL antigo expirar. Verifique separadamente A ou AAAA da zona direta e PTR da zona reversa. Atualizar uma zona não altera a outra automaticamente.

### Diagnostique uma resposta DNS negativa em cache {#diagnose-cached-negative-dns-answer}

**Compare a resposta autoritativa com o cache do resolvedor recursivo.** Às 10:00:00, o resolvedor guardou `NXDOMAIN` para `app.lab.example` por 120 segundos. Às 10:00:40, os dois servidores autoritativos tinham o novo registro `A`. Às 10:01:00, o resolvedor ainda retornava `NXDOMAIN`, com 60 segundos restantes para a resposta negativa.

**Mantenha o registro novo.** Anote o resolvedor, o código de resposta e o TTL restante. Às 10:02:05, repita a consulta `A` pelo mesmo resolvedor e confira o endereço do serviço. Uma consulta `AAAA` separada com `NOERROR`, seção de resposta vazia e o registro `SOA` da zona indica que o nome existe e não tem registro do tipo solicitado.

[Como os resolvedores recursivos armazenam respostas negativas](https://www.rfc-editor.org/rfc/rfc2308.html#section-5)

### Verifique a rota padrão do IPv6 (objetivo 3.4)

Um cliente recebe um endereço via DHCPv6 e resolve o registro AAAA de um servidor. Transferências locais funcionam, mas não há rota para fora da sub-rede. Confira o anúncio e o **tempo de vida do roteador**. Um valor zero orienta o host a excluir o emissor como roteador padrão. DHCPv6 atribui endereços sem fornecer o gateway padrão. No SLAAC, verifique também se o prefixo anunciado permite autoconfiguração.

### Escolha um caminho de acesso durante uma interrupção (objetivo 3.5)

Uma falha de roteamento em produção interrompe o acesso ao servidor intermediário habitual. Trocar a interface gráfica por SSH pelo mesmo caminho não resolve a indisponibilidade. Escolha um **console fora de banda** autorizado e acessível por outro caminho. Verifique os controles de identidade e o registro de sessões antes da manutenção. Quando o roteamento voltar, teste a administração pela rede de produção a partir do servidor intermediário e confirme que as consultas automáticas à API voltaram.

### Escolha uma interface de administração (objetivo 3.5)

Use **SSH** para uma sessão de linha de comando criptografada, uma **interface gráfica de usuário (GUI)** para uma visão interativa, ou uma **interface de programação de aplicações (API)** para repetir consultas de inventário. Um **console** local dá acesso direto quando os caminhos de rede falham. Um servidor de console remoto ainda precisa de uma rota funcional até o administrador. Teste sua rede de gerenciamento antes de depender dela na recuperação.

### Diferencie reservas e exclusões (objetivo 3.4)

Uma impressora precisa de um endereço previsível e ainda usa DHCP. Uma **reserva** associa o endereço à identidade do cliente. Um roteador configurado manualmente não usa concessão. Mantenha seu endereço fora da faixa dinâmica ou use uma **exclusão**. Verifique a concessão da impressora e compare o gateway e o resolvedor oferecidos com as opções aprovadas. Se o adaptador mudar, veja o identificador do cliente antes de modificar o escopo.

### Proteja a transferência e verifique as visões do DNS (objetivo 3.4)

O resolvedor interno deve retornar o endereço privado da aplicação. O público deve retornar o endereço do serviço público. Consulte cada resolvedor a partir da rede prevista e registre a resposta e o TTL. Em DNS com visões distintas, as respostas diferem por projeto. Confira o resolvedor do cliente e a visão configurada antes de mudar qualquer zona.

Um secundário autorizado precisa receber o novo serial da zona interna. A assinatura de transação (TSIG) autentica mensagens DNS com um segredo compartilhado e protege a integridade. Para proteger o conteúdo em trânsito, use transferência de zona por TLS com autenticação e autorização dos pares, quando houver suporte. Confirme se primário e secundário concordam no serial e se apenas secundários autorizados transferem dados. A resposta pública é independente. [Especificação de TSIG](https://www.rfc-editor.org/rfc/rfc8945) · [Requisitos para transferir zonas por TLS](https://www.rfc-editor.org/rfc/rfc9103#section-7.5)

### Verifique DNSSEC em DNS criptografado (objetivo 3.4) {#check-dnssec-over-encrypted-dns}

O laboratório exige conexão autenticada de DNS sobre HTTPS (DoH) e validação de DNSSEC. Os dois resolvedores passam no teste de conexão DoH. O resolvedor A retorna a resposta esperada para um registro com assinatura válida. Rejeita o registro fornecido com assinatura inválida e registra uma falha de validação de DNSSEC. O resolvedor B retorna as duas respostas.

Aprove A para essa política. Registre o resultado da conexão DoH e os dois resultados de DNSSEC para o mesmo resolvedor. A conexão criptografada confirma a proteção do transporte nesse teste. Os dois registros assinados permitem verificar se o resolvedor exige validação.

[Requisitos de validação de DNSSEC](https://www.rfc-editor.org/rfc/rfc4035#section-5)

## Próximos passos

Continue com [Conceitos de computação em nuvem e infraestrutura (em inglês)](https://simeononsecurity.com/network-plus/cloud-computing-infrastructure-concepts/) ou volte ao [curso Network+](/network-plus-start/).

## Laboratório progressivo, etapa 05: serviços de rede

Amplie a [topologia compartilhada do curso](/network-plus-start/#laboratório-progressivo-n10-009) em uma cópia isolada do simulador. Salve a situação inicial como `05-before`.

**Monte e verifique.** Crie um diagrama, uma configuração, uma captura, um registro, um chamado ou um relatório de teste sobre DORA e retransmissão DHCP, resolução recursiva, transferências protegidas, visões de DNS, DNSSEC, DoH, DoT, NTP, PTP, NTS, administração via VPN, servidores intermediários e arquiteturas. Vincule cada decisão a R1, R2, SW1, SW2, AP1, SRV1 ou a um dispositivo final. Registre o resultado esperado e o observado.

### Introdução da falha e recuperação

Aponte o retransmissor DHCP para um endereço errado. Demonstre a ausência da oferta, corrija o endereço e renove a concessão do cliente.

### Localizar a falha na concessão DHCP (objetivos 3.4 e 5.3) {#locate-failed-dhcp-lease}

PC-A ainda acessa SRV1 com uma concessão DHCP válida. PC-B começa sem concessão. As duas portas pertencem à VLAN 10. Use os registros fornecidos para localizar o primeiro ponto de falha.

| Observação | Interpretação |
|---|---|
| O `DHCPDISCOVER` de PC-B chega a R1 na VLAN 10. | A difusão do cliente chega ao retransmissor. |
| R1 encaminha a solicitação para um endereço de servidor incorreto. | O destino do retransmissor difere do endereço de SRV1 na configuração de referência. |
| SRV1 não registra uma solicitação de PC-B. O conjunto `USERS` tem sete endereços livres. | A falha ocorre antes de SRV1 alocar um endereço. |

Restaure SRV1 como destino do retransmissor no laboratório. Inicie uma nova troca em PC-B. Registre a descoberta, a oferta, a solicitação e a confirmação (DORA). Compare endereço, prefixo, gateway e servidor DNS com o plano do laboratório. A conexão de PC-A confirma o serviço apenas para esse cliente.

[Atribuição de endereços por DHCP, RFC 2131](https://www.rfc-editor.org/rfc/rfc2131.html#section-3.1)

### Entrega e critério de aprovação

Entregue **`05-network-services-connectivity-options-architecture.md`** com objetivo, nós afetados, risco, reversão, evidências do estado inicial, da falha e da recuperação e confirmação da limpeza.

**Aprovado.** O registro cobre todos os assuntos, comprova o diagnóstico e mostra a recuperação do serviço e a limpeza.

[Etapa anterior (em inglês)](https://simeononsecurity.com/network-plus/mastering-network-ports-protocols-guide-secure-communication-networking/) | [Etapa seguinte](/network-plus/routing-technologies-concepts/)

### Procedimento repetível e exemplo preenchido

Ative DHCP em SRV1. Crie o conjunto `USERS` com gateway `10.10.10.1`, DNS `10.10.30.10`, endereço inicial `10.10.10.100` e máscara `255.255.255.0`. Em R1 G0/1.10, adicione `ip helper-address 10.10.30.10`. Defina 25 endereços no conjunto e configure PC-A para DHCP. Espere um endereço disponível entre `10.10.10.100` e `10.10.10.124` com prefixo /24. No modo de simulação, registre descoberta, oferta, solicitação e confirmação (DORA). As amostras de tempo fornecidas são `NTPv4 source 10.10.30.10, stratum 3, offset 4 ms`, `NTS cookie accepted, authenticated NTP exchange` e `PTP grandmaster GM1, offset 180 ns`. Use dados de projeto para DoH, DoT, transferências protegidas e servidores intermediários. O Packet Tracer não oferece implementações completas desses mecanismos.

### Referências principais

- [Objetivos do exame CompTIA Network+ N10-009](https://comptiacdn.azureedge.net/webcontent/docs/default-source/exam-objectives/comptia-network-n10-009-exam-objectives-%284-0%29-%281%29.pdf?sfvrsn=f31cc6c4_4)
- [Objetivos vigentes do N10-009, versão 6.0 (PDF)](https://lecbyo.files.cmp.optimizely.com/download/35a7403ab73211ef9dcda6f347fbf652)
