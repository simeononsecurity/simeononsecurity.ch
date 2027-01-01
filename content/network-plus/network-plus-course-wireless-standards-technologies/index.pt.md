---
title: "CompTIA Network+ N10-009: padrões Wi-Fi e planejamento de canais"
date: 2023-07-11
toc: true
draft: false
description: "Compare padrões Wi-Fi, bandas, taxas PHY, canais e roaming em um exercício de planejamento de rádio para o Network+ N10-009."
lastmod: 2027-01-01
genre: ["CompTIA Network+", "N10-009", "Redes de computadores", "Curso de certificação"]
tags: ["CompTIA Network+", "N10-009", "Padrões Wi-Fi", "Laboratório de redes", "Diagnóstico de redes", "Preparação para a prova"]
cover: "/img/cover/A_cartoon_illustration_showcasing_different_wi.webp"
coverAlt: "Ilustração de aparelhos de rede sem fio e seus sinais."
coverCaption: "Padrões, canais e cobertura de redes Wi-Fi"
---

[Volte ao curso Network+](/network-plus-start)

Para planejar um canal ou investigar a desconexão de um notebook, compare os padrões, as bandas e as medições da rede. Essas decisões fazem parte da **certificação CompTIA Network+**. A lição cobre os **padrões 802.11**, as frequências, o alcance, a agregação de canais, as antenas, a criptografia e a configuração de SSIDs.

______

## Compare os padrões 802.11

A família 802.11 define as especificações de redes locais sem fio (WLANs), conhecidas como Wi-Fi. A tabela mostra as bandas mais comuns e os limites de taxa para cada variante.

| Padrão | Ano | Banda de frequência | Taxa máxima da camada física (PHY) |
|---|---|---|---|
| 802.11a | 1999 | 5 GHz | 54 Mbit/s |
| 802.11b | 1999 | 2,4 GHz | 11 Mbit/s |
| 802.11g | 2003 | 2,4 GHz | 54 Mbit/s |
| 802.11n | 2009 | 2,4 GHz / 5 GHz | Até 600 Mbit/s |
| 802.11ac | 2013 | 5 GHz | Até 6,93 Gbit/s |
| 802.11ax (Wi-Fi 6) | 2019 (certificação) | 2,4 GHz / 5 GHz | Até 9,6 Gbit/s |
| 802.11ax (Wi-Fi 6E) | 2021 (certificação) | 6 GHz (extensão) | Até 9,6 Gbit/s |

O IEEE publicou o [802.11ac em 2013](https://ieeexplore.ieee.org/document/7797535/) e o [802.11ax em 2021](https://standards.ieee.org/ieee/802.11ax/7180/). Os dois últimos anos da tabela indicam o início das certificações [Wi-Fi 6](https://www.wi-fi.org/news-events/newsroom/wi-fi-certified-6-delivers-new-wi-fi-era) e [Wi-Fi 6E](https://www.wi-fi.org/news-events/newsroom/wi-fi-alliance-delivers-wi-fi-6e-certification-program). O Wi-Fi 6E estende o 802.11ax à banda de 6 GHz. Antes de ativá-la, verifique as regras locais e a compatibilidade dos aparelhos. A tabela mostra os limites da camada física. Em um canal de 80 MHz, um cliente 802.11ac de um fluxo espacial chega a cerca de 433 Mbit/s PHY em condições ideais, mesmo com um ponto de acesso de oito fluxos. O limite teórico de 6,93 Gbit/s exige 160 MHz e oito fluxos. Compare a taxa negociada com a vazão medida pela aplicação e registre largura, fluxos, interferência e carga. [Tabela de taxas do 802.11ac](https://www.qualcomm.com/content/dam/qcomm-martech/dm-assets/documents/Research_IEEE802.11ac_The_Next_Evolution_of_Wi_Fi.v2.20120511.pdf)

______

## Frequências, alcance e agregação de canais

A escolha da banda afeta a cobertura, a interferência e a largura de canal disponível. Verifique as condições locais para cada banda.

### Frequências e alcance

- **2,4 GHz**: Geralmente alcança distâncias maiores. Fornos de micro-ondas e telefones sem fio são exemplos de fontes de interferência.

- **5 GHz**: Costuma oferecer mais largura de canal e menos interferência do que 2,4 GHz. O sinal tende a sofrer mais atenuação com a distância e com obstáculos.

- **6 GHz**: O Wi-Fi 6E oferece mais espectro e canais onde a regulamentação permite. O ponto de acesso e o cliente precisam oferecer suporte à banda. Com potência e instalação equivalentes, 6 GHz costuma atravessar paredes com mais dificuldade que 2,4 GHz. Planeje a posição dos pontos de acesso com base em uma vistoria de cobertura.

### Canais

A regulamentação local determina quais canais estão disponíveis e em quais condições.

**Regras locais.** Nos Estados Unidos, a Federal Communications Commission (FCC) regula dispositivos sem fio na Parte 15 de suas normas.

**Agregação de canais.** Combinar canais cria uma faixa mais larga e permite taxas maiores. Meça a ocupação e verifique a reutilização antes de aumentar a largura.

______

## Antenas, modos de segurança e configurações de SSID

Escolha a antena para a área de cobertura. Configure o modo de segurança de acordo com os clientes e as credenciais que você precisa gerenciar.

### Tipos de antena

Pontos de acesso usam padrões de radiação diferentes para cobrir áreas distintas.

- **Omnidirecional**: Espalha o sinal em várias direções. Serve para atender a região ao redor do ponto de acesso.

- **Direcional**: Concentra o sinal em uma direção. É útil para alcançar um ponto mais distante nessa direção.

### Modos de criptografia

Selecione autenticação e criptografia juntas. Prefira WPA3 quando os clientes oferecerem suporte. Para os que dependem de WPA2, use CCMP com AES. WPA e TKIP são opções obsoletas.

| Modo | Autenticação típica | Uso |
|---|---|---|
| WPA2-Personal | Frase secreta compartilhada (PSK) | Rede pequena com clientes compatíveis |
| WPA3-Personal | Autenticação simultânea entre iguais (SAE) | Rede pessoal com dispositivos WPA3 |
| WPA2-Enterprise | 802.1X e EAP com servidor de autenticação | Usuários gerenciados com credenciais individuais |
| WPA3-Enterprise | 802.1X e EAP com as proteções do WPA3 | Usuários e infraestrutura compatíveis |

Mantenha esses controles mesmo ao esconder o SSID ou aplicar um filtro MAC. Os [objetivos da CompTIA para o N10-009](https://comptiacdn.azureedge.net/webcontent/docs/default-source/exam-objectives/comptia-network-n10-009-exam-objectives-%284-0%29-%281%29.pdf?sfvrsn=f31cc6c4_4) incluem 6 GHz, WPA2, WPA3 e a autenticação pessoal e empresarial.
- [Objetivos vigentes do N10-009, versão 6.0 (PDF)](https://lecbyo.files.cmp.optimizely.com/download/35a7403ab73211ef9dcda6f347fbf652)

### Configurações de SSID

O identificador do conjunto de serviços (SSID) é o nome que o cliente vê na lista de redes. Algumas configurações comuns são:

- **Conjunto básico de serviços (BSS)**: Em modo infraestrutura, representa um ponto de acesso (AP) e seus clientes associados.

- **Conjunto estendido de serviços (ESS)**: Vários pontos de acesso interligados formam uma rede lógica.

- **Conjunto básico de serviços independente (ad hoc)**: Os dispositivos se conectam diretamente, sem ponto de acesso.

- **Roaming**: Um cliente muda de ponto de acesso dentro do ESS. Verifique a continuidade da conexão durante a mudança.

______

Para se preparar para a **certificação CompTIA Network+**, pratique como selecionar a banda, o canal, a antena e a autenticação conforme a instalação e os dispositivos.

Confira a regulamentação e a compatibilidade ao mudar a configuração. Valide o resultado com uma vistoria de cobertura.

Ao comparar planos de canais, observe a mesma área da planta e o mesmo intervalo de maior movimento. Inclua os pontos de acesso vizinhos na análise e considere o tempo de uso compartilhado do meio. [Guia da Cisco Meraki para Wi-Fi de alta densidade](https://documentation.meraki.com/Platform_Management/Dashboard_Administration/Design_and_Configure/Architectures_and_Best_Practices/Cisco_Meraki_Best_Practice_Design/High_Density_Wi-Fi_Deployments)

## Referências

- [Comissão Federal de Comunicações dos Estados Unidos (FCC)](https://www.fcc.gov/)
- [Certificações da Wi-Fi Alliance](https://www.wi-fi.org/)

## Identifique a rede sem fio e o ponto de acesso (objetivo 2.3)

Um ESS usa o mesmo SSID em diversos pontos de acesso. O BSSID identifica cada interface de rádio. Redes vizinhas independentes também usam SSIDs iguais. Ao investigar um problema, confirme o ponto de acesso pelo BSSID, pelo canal e pelo inventário do controlador.

### Planeje um segundo ponto de acesso e verifique o roaming (objetivos 2.3 e 5.4)

Proponha um segundo AP de funcionários no papel. Mantenha separado o AP de IoT do laboratório compartilhado. Em uma rede de **infraestrutura**, clientes se associam a um AP. Em uma rede **ad hoc**, dispositivos se conectam diretamente. Uma **malha** interliga nós para transportar tráfego. Uma ponte **ponto a ponto** liga dois locais fixos, muitas vezes com antenas direcionais.

Um **AP autônomo** mantém sua própria configuração. Um **AP leve** recebe a política de um controlador. Use o mesmo nome de rede de funcionários, também chamado de identificador do conjunto estendido de serviços (ESSID), e definições de segurança compatíveis nos dois APs. Registre um BSSID diferente para cada rádio.

- **Plano de canais.** Nos Estados Unidos, para canais de 20 MHz em 2,4 GHz, escolha entre 1, 6 e 11 após verificar a ocupação. Em uma vistoria fictícia com uso alto no canal 1, moderado no 6 e nulo no 11, comece com 20 MHz no canal 11 para um AP e repita o teste. Canais mais largos ocupam mais espectro. Meça a ocupação além da potência recebida.
- **Regras de operação.** O IEEE 802.11h inclui seleção dinâmica de frequência (DFS) e controle de potência. Nos canais de 5 GHz sujeitos a DFS, detectar radar exige mudar de canal. Compare as mudanças com os horários de desconexão.
- **Direcionamento de banda.** O AP incentiva dispositivos compatíveis a passar para outra banda, como 5 GHz. O cliente decide a qual rede se associa. Confirme suporte a 6 GHz tanto no dispositivo quanto no AP antes de contar com a capacidade adicional.

**Caso de roaming.** Um notebook passa de uma sala para outra. O sinal continua forte, o BSSID muda e a autenticação falha. Compare o perfil de segurança do segundo AP e os registros de autenticação. Se o cliente autenticar, mas perder acesso ao gateway, compare as VLANs atribuídas. Subtraia o ruído em dBm da potência recebida em dBm para obter a relação sinal-ruído (SNR) em dB. No depósito, o resultado é `−74 − (−89) = 15 dB`.

## Próximos passos

Continue com [Tecnologias celulares e comunicação sem fio (em inglês)](https://simeononsecurity.com/network-plus/network-plus-course-cellular-technologies-wireless-communication/) ou volte ao [curso Network+](/network-plus-start/).

## Laboratório progressivo, etapa 09: padrões de redes sem fio

Amplie a [topologia compartilhada do curso](/network-plus-start/#laboratório-progressivo-n10-009) em uma cópia isolada do simulador. Salve a situação inicial como `09-before`.

**Objetivo e tarefas:** Posicione AP1 e um segundo AP proposto em uma planta. Registre SSID, BSSID, banda, canal, largura, segurança, antena e tipo de cliente. Analise seis amostras de RSSI, ruído e SNR. Explique 802.11h, direcionamento de banda, roaming e a diferença entre APs autônomos e leves. Diferencie taxa PHY e vazão medida.

### Evidências esperadas

Guarde saídas de comandos, dados de pacotes, contadores, diagramas ou registros que comprovem os resultados. Compare as observações com a topologia e com o plano de endereçamento. Explique cada divergência antes de mudar a configuração.

### Introdução da falha e recuperação

Coloque os dois APs no mesmo canal largo. Registre o risco de contenção, ajuste o plano e salve a disposição corrigida.

### Entrega e critério de aprovação

Entregue **`09-wireless-channel-plan.md`** com objetivo, nós afetados, risco, procedimento de reversão, evidências do estado inicial, da falha e da recuperação e confirmação da limpeza.

**Aprovado:** O plano relaciona largura de canal, sobreposição, sinal, ruído, antena, roaming e segurança com as medições.

[Etapa anterior](/network-plus/address-resolution-protocol-arp-neighbor-discovery-protocol-ndp/) | [Etapa seguinte](/network-plus/network-plus-course-wireless-security-iot-access/)

### Procedimento reproduzível e exemplo preenchido

O Packet Tracer fornece registros de associação. Para a análise de radiofrequência, use as amostras de planta fornecidas: `Lobby -55/-92/37 dB, Office -62/-91/29 dB, Conference -67/-90/23 dB, Storage -74/-89/15 dB, Hall -59/-92/33 dB, Exterior -78/-88/10 dB`. Cada conjunto traz RSSI, ruído e SNR. Selecione o canal e a largura a partir das informações disponíveis e identifique as amostras como fornecidas.

**Qual canal escolher?** As seis amostras descrevem a recepção. Faça uma análise de espectro e consulte o inventário dos APs para saber a ocupação e os canais das rádios vizinhas. Em um cenário fictício separado, quatro APs próximos dispõem de quatro canais adjacentes de 20 MHz dentro de um bloco de 80 MHz. Se cada AP usar o bloco inteiro, os quatro reutilizarão o mesmo canal. Comece com um canal de 20 MHz por AP e compare vazão, retransmissões e tempo de ocupação do meio durante o período de maior carga. [Guia da Cisco Meraki para Wi-Fi de alta densidade](https://documentation.meraki.com/Platform_Management/Dashboard_Administration/Design_and_Configure/Architectures_and_Best_Practices/Cisco_Meraki_Best_Practice_Design/High_Density_Wi-Fi_Deployments)

### Referências principais

- [Objetivos do exame CompTIA Network+ N10-009](https://comptiacdn.azureedge.net/webcontent/docs/default-source/exam-objectives/comptia-network-n10-009-exam-objectives-%284-0%29-%281%29.pdf?sfvrsn=f31cc6c4_4)
- [Padrão IEEE 802.11](https://standards.ieee.org/ieee/802.11/10548/)
