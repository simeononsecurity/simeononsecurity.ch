---
title: "CompTIA Network+ N10-009: Ferramentas de rede, recuperação do gateway e vizinhos"
date: 2023-07-29
toc: true
draft: false
description: "Verifique os gateways e compare os registros LLDP das duas pontas do enlace com o plano de cabeamento."
genre: ["CompTIA Network+", "N10-009", "Redes de computadores", "Curso de certificação"]
tags: ["CompTIA Network+", "N10-009", "Ferramentas de rede", "Laboratório de redes", "Diagnóstico de redes", "Preparação para a prova"]
cover: /img/cover/An_engaging_cartoon-style_illustration_showing_a_network_professional.webp
coverAlt: Uma ilustração envolvente em estilo cartoon mostrando um profissional de rede usando com confiança várias ferramentas e comandos para solucionar problemas em uma rede.
coverCaption: Potencialize Suas Habilidades de Solução de Problemas em Redes!
lastmod: 2027-01-02
archive-genres: ["Análise WiFi", "Captura de Pacotes", "Certificação CompTIA Network+", "Configuração de Rede", "Ferramentas de Rede", "Solução de Problemas em Redes", "Teste de Largura de Banda", "Utilitários de Linha de Comando"]
archive-tags: ["Analisador de Protocolos", "Analisador NetFlow", "arp", "Certificação Network Plus", "Configuração de Dispositivo", "Documentação e Treinamento", "Emulador de Terminal", "Ferramentas de Software de Rede", "hostname", "ipconfig", "iperf", "netstat", "nslookup", "ping", "route", "Scanner de IP", "Servidor TFTP", "show config", "show interface", "show route", "Tabelas de Roteamento", "Testador de Velocidade de Banda", "traceroute"]
---

{{< section-alias "clique-aqui-para-retornar-à-página-do-curso-network-plus" >}}

[Clique Aqui para Retornar à Página do Curso Network Plus](/network-plus-start)

No campo de redes, ter as **ferramentas de software de rede** e **ferramentas de linha de comando** certas pode fazer uma diferença significativa na solução de problemas e no gerenciamento eficaz das redes. Seja você um candidato se preparando para o Exame de Certificação CompTIA Network+ ou simplesmente buscando aprimorar suas habilidades em redes, entender essas ferramentas e comandos é essencial. Neste artigo, exploraremos as principais ferramentas de software de rede e ferramentas de linha de comando que todo profissional de rede deve conhecer.

## Introdução

Profissionais de redes dependem de uma variedade de ferramentas de software e utilitários de linha de comando para diagnosticar problemas de rede, analisar o tráfego de rede e configurar dispositivos de rede. Essas ferramentas ajudam a monitorar o desempenho da rede, identificar gargalos e garantir operações de rede suaves. Vamos explorar algumas das ferramentas de software de rede e ferramentas de linha de comando mais essenciais e amplamente usadas na indústria.

______

## Ferramentas de Software de Rede

| Ferramenta/Comando | Descrição |
|--------------|-------------|
| **Analisador WiFi** | Um analisador WiFi é uma ferramenta usada para examinar e otimizar redes sem fio. Ele fornece informações detalhadas sobre pontos de acesso próximos, intensidade do sinal, interferência de canal e outras métricas relevantes. Usando um analisador WiFi, administradores de rede podem identificar os melhores canais para suas redes sem fio, detectar fontes de interferência e otimizar o desempenho do WiFi. |
| **Analisador de Protocolos / Captura de Pacotes** | Um analisador de protocolos (também conhecido como ferramenta de captura de pacotes) é usado para capturar e analisar o tráfego de rede no nível de pacotes. Ele permite que profissionais de rede inspecionem pacotes individuais, analisem protocolos, solucionem problemas de rede e realizem avaliações de segurança de rede. Analisadores de protocolo populares incluem Wireshark e tcpdump, que oferecem recursos extensivos para captura e análise de pacotes de rede. |
| **Testador de Velocidade de Banda** | Um testador de velocidade de banda mede a velocidade e qualidade de uma conexão de internet. Ele ajuda a avaliar o desempenho da rede e identificar possíveis limitações de largura de banda. Ferramentas como Ookla Speedtest e Fast.com são comumente usadas para medir velocidades de upload e download, latência e outras métricas de desempenho de rede. |
| **Scanner de Portas** | Um scanner de portas é uma ferramenta de rede usada para descobrir portas abertas em um sistema alvo. Ele permite que administradores de rede avaliem a segurança de sua rede identificando portas abertas que podem ser vulneráveis a ataques. Nmap é uma ferramenta popular e poderosa de varredura de portas que pode escanear portas abertas, detectar serviços em execução nessas portas e fornecer informações sobre vulnerabilidades potenciais. |
| **Servidor Trivial File Transfer Protocol (TFTP)** | Um servidor Trivial File Transfer Protocol (TFTP) permite a transferência fácil de arquivos entre dispositivos de rede. É comumente usado para transferir arquivos de configuração, atualizações de firmware e outros arquivos relacionados à rede. Tftpd32 e SolarWinds TFTP Server são softwares de servidor TFTP amplamente usados. |
| **Analisadores NetFlow** | Analisadores NetFlow coletam e analisam dados de fluxo de dispositivos de rede para fornecer insights sobre padrões de tráfego, uso de largura de banda e desempenho de aplicações. Eles auxiliam no monitoramento da rede, planejamento de capacidade e solução de problemas. Ferramentas como SolarWinds NetFlow Traffic Analyzer e PRTG Network Monitor oferecem capacidades abrangentes de análise NetFlow. |
| **Emulador de Terminal** | Um emulador de terminal permite que profissionais de rede acessem e gerenciem dispositivos remotos usando interfaces de linha de comando (CLI). Ele fornece uma interface baseada em texto para configurar e solucionar problemas em dispositivos de rede. Emuladores de terminal populares incluem PuTTY (para Windows) e Terminal (integrado para macOS e Linux). |
| **Scanner de IP** | Um scanner de IP é usado para descobrir hosts e dispositivos ativos em uma rede. Ele escaneia uma faixa de endereços IP para identificar dispositivos que estão online no momento. Advanced IP Scanner e Angry IP Scanner são ferramentas populares de varredura de IP que fornecem informações sobre os dispositivos descobertos, como endereço IP, endereço MAC e portas abertas. |

### Escolha o método de transferência para preparar dispositivos (objetivo 1.4)

Um ponto de acesso antigo lê uma imagem pública de inicialização por TFTP. Na captura autorizada, a primeira solicitação chega à porta UDP 69 e o servidor responde de uma porta escolhida para a transferência. TFTP não fornece autenticação de usuário nem criptografia. Limite a exceção à leitura pela rede de provisionamento. Use um serviço autenticado e criptografado para configurações com credenciais. Antes de aprovar, verifique a imagem e o bloqueio do acesso feito de outra rede. [Especificação do TFTP, RFC 1350](https://www.rfc-editor.org/rfc/rfc1350)


______

## Ferramentas de Linha de Comando

| Ferramenta/Comando | Descrição |
|--------------|-------------|
| **Ping** | O comando ping é uma ferramenta fundamental de solução de problemas de rede usada para testar a conectividade entre dispositivos. Ele envia uma mensagem ICMP Echo Request para um endereço IP alvo e aguarda uma resposta ICMP Echo Reply. Ao analisar o tempo de resposta do ping e a taxa de sucesso, os administradores de rede podem determinar se um dispositivo está acessível e avaliar a latência da rede. |
| **ipconfig / ifconfig / ip** | O comando ipconfig no Windows, o comando ifconfig no Linux e macOS, e o comando ip nas distribuições Linux modernas são usados para visualizar e configurar interfaces de rede em um dispositivo. Eles fornecem informações sobre endereços IP, máscaras de sub-rede, gateways padrão e outros parâmetros das interfaces de rede. |
| **nslookup / dig** | O comando nslookup no Windows e o comando dig no Linux e macOS são usados para consultar servidores DNS (Domain Name System) e recuperar informações sobre nomes de domínio, endereços IP e outros registros DNS. Esses comandos ajudam na solução de problemas de DNS e na verificação das configurações de DNS. |
| **traceroute / tracert** | O comando traceroute no Linux e macOS, e o comando tracert no Windows, são usados para rastrear a rota que os pacotes percorrem de um dispositivo de origem até um dispositivo de destino. Ele mostra os roteadores intermediários e seus tempos de resposta, ajudando os administradores de rede a identificar latência e problemas de roteamento. |
| **arp** | O comando arp exibe e modifica o cache do Protocolo de Resolução de Endereços (ARP), que mapeia endereços IP para endereços MAC em uma rede local. Ele ajuda na solução de problemas de conectividade de rede e na resolução de conflitos de endereços MAC. |
| **netstat** | O comando netstat fornece informações sobre conexões de rede, portas em escuta e estatísticas de rede em um dispositivo. Ele ajuda a monitorar a atividade da rede, identificar portas abertas e solucionar problemas de rede. |
| **hostname** | O comando hostname exibe o nome do host de um dispositivo. É útil para identificar dispositivos em uma rede e pode ser usado em várias tarefas de administração de rede. |
| **route** | O comando route é usado para visualizar e modificar a tabela de roteamento em um dispositivo. Ele exibe a tabela de roteamento IP, que contém informações sobre destinos de rede e seus roteadores próximos associados. Este comando é crucial para solucionar problemas de roteamento de rede e configurar rotas estáticas. |
| **telnet** | O comando telnet permite que profissionais de rede estabeleçam uma sessão de linha de comando com um dispositivo remoto. É comumente usado para gerenciamento remoto, configuração e solução de problemas de dispositivos de rede. |
| **tcpdump** | O comando tcpdump é uma poderosa ferramenta de captura de pacotes disponível no Linux e macOS. Ele captura pacotes de rede e permite uma análise detalhada do tráfego de rede. O tcpdump oferece opções extensas de filtragem para focar em protocolos específicos ou condições de rede. |
| **nmap** | O Nmap é uma ferramenta versátil de varredura de rede usada para descoberta de hosts, enumeração de serviços e detecção de vulnerabilidades. Ele pode escanear grandes redes e fornece informações detalhadas sobre hosts descobertos, portas abertas e serviços em execução. |


______

## Comandos Básicos da Plataforma de Rede

Além das ferramentas de linha de comando mencionadas anteriormente, os administradores de rede frequentemente usam comandos específicos da plataforma para gerenciar e solucionar problemas em dispositivos de rede. Aqui estão alguns comandos básicos de plataforma de rede comumente usados:

| Ferramenta/Comando | Descrição |
|--------------|-------------|
| **`show interface`** | O comando `show interface` exibe informações detalhadas sobre as interfaces de rede em um dispositivo. Ele fornece estatísticas, parâmetros de configuração e status operacional de cada interface. Este comando é útil para diagnosticar problemas relacionados à interface e monitorar o desempenho da interface. |
| **`show config`** | O comando `show config` é usado para visualizar a configuração de um dispositivo de rede. Ele exibe a configuração em execução, incluindo configurações de interfaces, protocolos de roteamento, listas de controle de acesso (ACLs) e outras configurações específicas do dispositivo. Administradores de rede frequentemente usam este comando para verificar configurações do dispositivo e solucionar problemas relacionados à configuração. |
| **`show route`** | O comando `show route` mostra a tabela de roteamento de um dispositivo de rede. Ele exibe as rotas aprendidas pelo dispositivo e os roteadores próximos associados. Administradores de rede dependem deste comando para verificar informações de roteamento, solucionar problemas de roteamento e garantir o encaminhamento correto dos pacotes. |

**Configuração (5.5).** Na tabela, `show config` depende da plataforma. No Cisco IOS, `show running-config` mostra a configuração ativa e `show startup-config` a salva para a inicialização. Uma diferença explica por que uma alteração pode sumir após a reinicialização.

**Switch (5.5).** O exame cita `show mac-address-table`. Muitos switches Cisco usam `show mac address-table`. Compare o endereço MAC aprendido, a VLAN e a porta com a associação da porta de acesso em `show vlan`. Se a estação deve ficar na VLAN 30, mas ambas as consultas mostram a porta na VLAN 20, confira a atribuição antes de mudar os ajustes IP da estação.

______

## Considerações ao usar Ferramentas e Comandos de Software de Rede

Embora as ferramentas de software de rede e utilitários de linha de comando sejam recursos valiosos para profissionais de rede, é importante ter algumas considerações em mente:

### Revisão da Configuração do Dispositivo

Antes de usar ferramentas e comandos de software de rede, certifique-se de que você tem as permissões e direitos de acesso necessários aos dispositivos que está gerenciando. É crucial revisar as configurações dos dispositivos e entender o impacto potencial de quaisquer alterações ou comandos que você execute.

### Tabelas de Roteamento

Ao analisar o tráfego de rede ou solucionar problemas de roteamento, entender a tabela de roteamento dos seus dispositivos de rede é essencial. A tabela de roteamento determina como os pacotes são encaminhados em uma rede, e ter informações de roteamento precisas e atualizadas é crucial para uma gestão eficaz da rede.

### Documentação e Treinamento

Ferramentas de software de rede e utilitários de linha de comando frequentemente possuem documentação extensa e recursos de treinamento disponíveis. Aproveite esses recursos para se familiarizar com os recursos e capacidades das ferramentas que você usa. Candidatos ao exame CompTIA Network+ podem consultar os objetivos oficiais do exame CompTIA Network+ e materiais de estudo para uma cobertura aprofundada das ferramentas e comandos de rede.

## Sequência repetível de diagnóstico de um serviço

1. Verifique o estado da interface e o endereço atribuído. (`ipconfig /all`, `ip addr`)
2. Teste o gateway local. (`ping <gateway-address>`)
3. Teste um destino IP aprovado sem recorrer ao DNS. (`ping <approved-test-address>`)
4. Consulte um resolvedor conhecido e compare a resposta DNS esperada. (`nslookup example.com`, `dig example.com`)
5. Consulte a tabela de encaminhamento e trace o caminho. (`route`, `ip route`, `tracert example.com`, `traceroute example.com`)
6. Relacione as portas locais aos processos em escuta. (`netstat -ano`, `ss -tulpn`)
7. Defina a pergunta e o escopo antes de capturar pacotes. (Wireshark, `tcpdump`)

## Escolher a ferramenta conforme a pergunta

| Pergunta | Primeira ferramenta | Próxima verificação |
|---|---|---|
| **As configurações locais do host são válidas?** | `ipconfig`, `ip`, `ifconfig` | Compare endereço, prefixo, gateway e DNS com o plano da rede. |
| **Existe uma rota até o destino?** | Windows [`route print`](https://learn.microsoft.com/en-us/windows-server/administration/windows-commands/route_ws2008) · Linux `ip route` | Confira o prefixo correspondente e o próximo salto. Trace o caminho para observar quais saltos respondem. |
| **O DNS responde?** | `nslookup`, `dig` | Consulte um resolvedor conhecido e compare a resposta com a do servidor autoritativo. |
| **Qual serviço escuta localmente?** | `netstat`, `ss` | Associe a porta ao processo e confirme quem responde pelo serviço. |
| **O que passou pela interface?** | Wireshark, `tcpdump` | Salve uma captura curta em formato pcapng e registre o filtro. |
| **Quais hosts expõem o serviço?** | Nmap | Limite a verificação aos sistemas autorizados. |

O terceiro salto não responde. O quarto e o destino respondem. O tráfego desse registro continuou. Roteadores às vezes limitam respostas ICMP. Teste o serviço antes de declarar uma falha. [RFC 1812](https://www.rfc-editor.org/rfc/rfc1812.html#section-4.3.2.8)

[Microsoft nslookup](https://learn.microsoft.com/en-us/windows-server/administration/windows-commands/nslookup) · [Microsoft netstat](https://learn.microsoft.com/en-us/windows-server/administration/windows-commands/netstat) · [Manual oficial do Nmap](https://nmap.org/book/man.html). Registre o horário da observação, a interface, o endereço de origem, o destino, o comando e o resultado.

______

## Conclusão

Ferramentas de software de rede e utilitários de linha de comando desempenham um papel vital na solução de problemas, análise e configuração de redes. Ao explorar e entender essas ferramentas, os profissionais de rede podem gerenciar e manter redes de forma eficiente, garantindo desempenho e confiabilidade ótimos. Seja você um candidato ao Exame de Certificação CompTIA Network+ ou alguém que deseja aprimorar suas habilidades em redes, dominar essas ferramentas o capacitará em sua jornada na área de redes.

## Referências

- [Wireshark](https://www.wireshark.org/)
- [tcpdump](https://www.tcpdump.org/)
- [Ookla Speedtest](https://www.speedtest.net/)
- [Fast.com](https://fast.com/)
- [Nmap](https://nmap.org/)
- [SolarWinds NetFlow Traffic Analyzer](https://www.solarwinds.com/netflow-traffic-analyzer)
- [PRTG Network Monitor](https://www.paessler.com/prtg)
- [PuTTY](https://www.putty.org/)
- [Advanced IP Scanner](https://www.advanced-ip-scanner.com/)
- [Angry IP Scanner](https://angryip.org/)
- [Tftpd32](https://tftpd32.jounin.net/)
- [Servidor TFTP SolarWinds](https://www.solarwinds.com/free-tools/free-tftp-server)
- [Objetivos do Exame CompTIA Network+](https://www.comptia.org/certifications/network)
- [Referência dos comandos do Windows: nslookup](https://learn.microsoft.com/en-us/windows-server/administration/windows-commands/nslookup)
- [Referência dos comandos do Windows: netstat](https://learn.microsoft.com/en-us/windows-server/administration/windows-commands/netstat)
- [Manual oficial do Nmap](https://nmap.org/book/man.html)
- [Objetivos atuais do exame CompTIA Network+ N10-009, versão 6.0 (PDF)](https://lecbyo.files.cmp.optimizely.com/download/35a7403ab73211ef9dcda6f347fbf652)

## Comparar protocolos de descoberta de vizinhos (objetivo 5.5)

O LLDP é o protocolo de descoberta da camada de enlace do IEEE, independente de fabricante. O CDP é o protocolo de descoberta proprietário da Cisco. Quando ativos, ambos anunciam aos vizinhos a identidade, a porta e os recursos do dispositivo. Escolha um protocolo compatível com as duas pontas, confira a correspondência entre as portas e siga a política antes de ativar a descoberta em segmentos não confiáveis.

### Verifique um uplink pelas duas pontas {#verify-uplink-neighbor}

O plano de cabeamento aprovado liga o switch A ao switch B. Um registro LLDP recente no uplink indica o switch C. Por sua vez, o switch C indica o switch A na porta correspondente. Compare as interfaces locais e os identificadores anunciados das portas remotas com o plano. Uma entrada antiga de vizinho ou uma única etiqueta de porta fornece evidência mais fraca.

Registre a divergência de topologia e peça à pessoa responsável pela rede que rastreie o cabo previsto antes da alteração. Após a correção, verifique se os dois switches informam o vizinho e a porta esperados. [Referência da Cisco para monitoramento de LLDP](https://www.cisco.com/c/en/us/td/docs/switches/lan/catalyst9300/software/release/17-18/configuration_guide/int_hw/b_1718_int_and_hw_9300_cg/configuring_lldp__lldp_med__and_wired_location_service.html)

## Interpretar dados de alimentação e resolução de endereços (objetivo 5.5)

**Alimentação.** Em switches PoE compatíveis, a família `show power` mostra dados de alimentação. No Cisco Catalyst, `show power inline` indica a potência total disponível, o consumo e o estado das portas. Dos 120 W, o switch já alocou 110 W. Um novo ponto de acesso pede 15 W, ou seja, 5 W acima dos 10 W restantes. Verifique o limite da porta e o motivo da recusa antes de suspeitar do cabo.

**Vizinhos.** Em um roteador compatível, use `show arp` para comparar cada IPv4 com o endereço físico e a interface local. Após acessar SRV1 via R1, o PC-A deve conhecer o MAC do gateway local. R1 resolve o endereço do servidor na VLAN de servidores diretamente conectada. A ausência de uma entrada antes do tráfego diz pouco. Repita a verificação após uma tentativa de conexão autorizada.

Se o simulador não oferecer PoE, pratique com esses valores. Identifique o cálculo separadamente dos dados observados no dispositivo.

### Escolher evidências para uma falha em um só sentido (objetivo 5.5)

O gráfico mostra solicitações sem respostas. O responsável pelo serviço relata transações bem-sucedidas. Confira o ponto de observação antes de concluir que houve perda de pacotes.

| Pergunta | Evidência adequada |
|---|---|
| O monitor registrou os dois sentidos? | Compare as portas de origem e os sentidos do espelhamento no switch com o caminho documentado. Um destino de espelhamento sobrecarregado perde cópias mesmo quando o encaminhamento em produção funciona. |
| Existe uma cópia dedicada do tráfego do enlace? | Um ponto de acesso de teste (TAP) copia o tráfego para análise. Alguns separam os sentidos em saídas distintas. Confira as duas entradas no registro de monitoramento autorizado. |
| O cabo chega à tomada prevista? | Um gerador de tons e uma sonda identificam o trecho. Um testador verifica o mapa dos fios. Nenhum detecta interferência de rádio. |
| O canal sem fio está ocupado? | Um analisador Wi-Fi mostra redes próximas, canais e níveis de sinal. Compare os dados com os contadores de tempo de ocupação do meio no ponto de acesso. Um teste de velocidade mede a vazão no caminho escolhido. |

**Decisão.** No exemplo, o monitor registrou apenas o sentido das solicitações. Documente a lacuna no monitoramento e compare uma amostra bidirecional autorizada com a mesma transação no registro da aplicação. Guarde apenas os dados autorizados.

## Próximos passos {#next-steps}

Continue com [Solução de problemas comuns de rede (em inglês)](https://simeononsecurity.com/network-plus/network-plus-course-troubleshooting-general-networking-issues/) e volte ao [curso Network+](/network-plus-start/).

## Laboratório progressivo, etapa 26: ferramentas de rede

Abra a [topologia compartilhada](/network-plus-start/#laboratório-progressivo-n10-009) em uma cópia isolada do simulador. Salve `26-before`.

**Objetivo e tarefas.** Crie uma pasta de evidências com horários UTC. Registre endereços, cache de vizinhos, rotas, DNS, sockets e testes de caminho. Inclua um fluxo autorizado e o resultado fornecido para SRV1. Anote plataforma, comando, resultado esperado, observação e interpretação.

### Evidências esperadas {#expected-evidence}

Salve as saídas dos comandos, os dados dos pacotes, os contadores ou os diagramas que comprovam cada resultado. Compare as observações com a topologia e o plano de endereçamento. Explique cada divergência antes de alterar o estado do laboratório.

### Falha e recuperação

Defina um gateway padrão errado no PC-A. Verifique separadamente enlace local, rota, DNS e serviço. Restaure o gateway, teste o serviço novamente e encerre a captura.

### Entrega e critério de aprovação

Entregue **`26-tool-transcript.txt`** com objetivo, nós, risco, reversão, evidências iniciais, da falha e da recuperação e confirmação da limpeza.

**Aprovado:** Sustente o diagnóstico com testes dentro do escopo do laboratório. Indique os comandos executados e identifique os registros que sustentam o diagnóstico. Repita o teste do serviço após a recuperação e registre o resultado.

[Etapa anterior (em inglês)](https://simeononsecurity.com/network-plus/network-plus-course-asset-disposal-sanitization-network-security/) | [Etapa seguinte](/network-plus/network-troubleshooting-methodology/)

### Procedimento repetível

Execute `ipconfig /all`, `arp -a`, `ping 10.10.30.10`, `tracert 198.51.100.1` e `nslookup app.lab.example` no console de PC-A no Packet Tracer. Use os comandos `show` da topologia no roteador e no switch. Registre pacotes no **modo de simulação**. A linha fornecida `10.10.30.10 tcp/80 open http` descreve um serviço observado. Evidências independentes seriam necessárias para confirmar uma vulnerabilidade.

### Referências principais

- [Objetivos do exame CompTIA Network+ N10-009](https://comptiacdn.azureedge.net/webcontent/docs/default-source/exam-objectives/comptia-network-n10-009-exam-objectives-%284-0%29-%281%29.pdf?sfvrsn=f31cc6c4_4)
- [Objetivos vigentes do N10-009, versão 6.0 (PDF)](https://lecbyo.files.cmp.optimizely.com/download/35a7403ab73211ef9dcda6f347fbf652)
- [Nmap](https://nmap.org/book/man.html)
