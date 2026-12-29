---
title: "Por que seu rover RTK fica em solução flutuante"
date: 2026-12-29
lastmod: 2026-12-29
toc: true
draft: true
description: "Diagnostique o RTK flutuante com a idade das correções, as mensagens RTCM recebidas e o estado da solução no UM980."
genre: ["Navegação por satélite"]
tags: ["RTK", "GNSS", "UM980", "RTCM", "NTRIP", "Diagnóstico de GNSS"]
cover: "/img/cover/rtk-rover-stuck-in-float.webp"
coverAlt: "Ilustração de um rover GNSS, uma estação de referência e o fluxo de correções entre os dois."
coverCaption: ""
---

Ontem, uma equipe de topografia obteve **RTK fixo** com o UM980 em um marco conhecido. Hoje, no mesmo ponto e com o mesmo serviço, o rover fica em **solução flutuante**. O cliente indica conexão. A equipe deve investigar o caminho das correções ou mudar a antena de lugar?

**Comece pelo rover e alinhe três registros.** Compare as mensagens recebidas, a idade das correções que o receptor informa usar e o estado da solução. Se os quadros param antes da queda de estado, siga o caminho dos dados. Se chegam observações compatíveis e o receptor usa dados recentes, confira o rastreamento e a adequação da referência ao local. A equipe é fictícia. A simulação mostra como ler os registros antes de mexer no equipamento.

## Por que o mesmo marco deixou de dar uma solução fixa

**O estado flutuante descreve a estimativa das ambiguidades de fase.** O receptor mede a fase da onda de rádio, mas inicialmente desconhece o número inteiro de comprimentos de onda entre satélite e antena. A solução flutuante estima números reais. A fixa resolve números inteiros. Continuidade, observações em comum e geometria dos satélites disponíveis influenciam essa resolução. A recepção e a geometria variam de um dia para o outro no mesmo lugar. [Fundamentos de RTK da ESA](https://gssc.esa.int/navipedia/index.php/RTK_Fundamentals)

**Conexão, uso de correções e resolução das ambiguidades são verificações separadas.** A sessão pode ficar aberta sem que a ponte envie dados ao receptor. Um quadro intacto pode estar atrasado. O receptor pode usar correções atuais e precisar de mais medições de fase contínuas. A contagem de satélites não informa quais satélites e frequências são comuns. Compare os três registros antes de intervir.

## Siga uma observação da base até o rover

**RTCM é o formato. NTRIP é um meio de transporte.** A base ou rede entrega o fluxo a um servidor de distribuição. O cliente escolhe o fluxo pelo ponto de montagem e envia os bytes à entrada de correções. Um rádio também entrega RTCM diretamente, sem servidor nem ponto de montagem. Observe primeiro a entrada do rover. [Visão geral do NTRIP pelo BKG](https://igs.bkg.bund.de/ntrip/about)

Confira se o ponto fornece uma **estação de referência virtual (VRS)**. Ela precisa da posição do rover, geralmente em mensagens NMEA GGA atualizadas enviadas pelo cliente. Se o provedor as exige, confirme a chegada. A cópia enviada ajuda a escolher ou gerar a referência. No GGA local, leia a qualidade da solução. Em um enlace de rádio direto, confira a saída da base e o enlace local. [Instruções da Unicore sobre conexão e GGA](https://en.unicore.com/faq/)

**Observe a entrada antes de mudar a montagem.** Faça uma captura passiva do lado do receptor ou registre exatamente os bytes encaminhados e indique que o ponto de captura é a ponte. Verifique separadamente porta, parâmetros seriais e cabeamento. O registro do servidor não comprova a entrega. O registro da ponte não comprova a aceitação pelo receptor.

Use um **decodificador RTCM 3 que confira a soma de verificação de cada quadro**. Anote tipo e hora de chegada e, quando disponíveis, identificador de estação e época de observação.

| O que chega | O que conferir |
| --- | --- |
| **Coordenadas de referência** | `1005` contém as coordenadas da antena de referência. `1006` inclui a altura. Aguarde o intervalo previsto para as mensagens menos frequentes. |
| **Observações de fase** | Mensagens multissinal (MSM) agrupam observações por constelação. `1074` é GPS MSM4 e `1094` é Galileo MSM4. Confirme dados periódicos e compatíveis para sinais rastreados nos dois pontos. |
| **Quadros válidos com épocas repetidas** | O horário do computador informa quando chegaram. As épocas no fluxo mostram se as observações avançam ou se a ponte entrega dados atrasados. |

**Parta do conjunto de mensagens configurado.** Confira a lista do provedor, formatos e sinais compatíveis. Compare identificadores em mensagens de coordenadas e observações da mesma estação. Após reconectar, registre mudanças e consulte o comportamento esperado da VRS ou do serviço. Veja o apêndice 2 do [manual de comandos N4 da Unicore, revisão 1.14](https://en.unicore.com/uploads/file/Unicore%20Reference%20Commands%20Manual%20For%20N4%20High%20Precision%20Products_V2_EN_R1.14.pdf), e a [descrição da interface RTCM da u-blox](https://content.u-blox.com/sites/default/files/documents/u-blox-F9-HPS-1.30_InterfaceDescription_UBX-22010984.pdf), que distingue quadros verificados e usados.

## Coloque a saída do receptor ao lado do registro de entrada

**Use um relógio de coleta.** Marque o horário quando o computador observa cada quadro e saída. Use um coletor ou sincronize os registros. Separe época, horário de chegada e idade diferencial. Compare épocas da mesma família para verificar a cadência. Para calcular o atraso absoluto, considere os relógios e as escalas de tempo.

Anote **firmware, fluxo, parâmetros das portas e montagem da antena**. Use as saídas existentes ou solicite pelo terminal as que faltam. Registre os ajustes para restaurá-los.

**Identifique o caminho serial.** O UPrecise mostra as mensagens na janela de fluxo e recebe correções na ferramenta RTCM. Se os programas não compartilham a porta, use um programa por porta ou uma saída de registro separada. Preserve a configuração salva. [Instruções do UPrecise da Unicore](https://en.unicore.com/faq/)

1. **Qualidade da solução.** `GPGGA 1` solicita GGA a 1 Hz na porta atual. O comando começa com GP e o exemplo com `$GNGGA`. Identifique GGA independentemente do prefixo. Separe pelas vírgulas sem descartar campos vazios. `qual` é o sexto valor depois do cabeçalho, ou o item 7 contando o cabeçalho. `4` indica fixo, `5` flutuante e `1` posicionamento autônomo.
2. **Idade informada.** `BESTNAVA 1` solicita o registro ASCII `BESTNAV` a 1 Hz. Após o delimitador (`;`), o `diff_age` de posição é o décimo segundo valor, depois do identificador da estação. É o item 13 no manual, que inclui o cabeçalho. Use o primeiro campo de idade, distinto do campo de velocidade. Idade zero no campo de posição significa ausência de correção diferencial em uso. Veja as seções 7.2.3 e 7.5.22.

**Compare os registros a cada amostra.** Anote se chegou uma observação válida desde a saída anterior do receptor e guarde os horários dos quadros. Se um quadro chegar após a amostra, compare com a próxima. Assim você identifica a ordem de uma interrupção curta e da mudança de estado.

## Ensaie uma interrupção com a antena imóvel

O grupo precisa de um caso de comparação. Deixe a antena imóvel sob céu aberto e comece com uma fonte que já produza solução fixa estável. Se o fluxo atual sempre fica em **flutuante**, faça o teste com fonte comprovada. Faça isso sem trabalho de posicionamento em andamento.

1. **Registre a referência.** Guarde um intervalo com qualidade GGA `4`, observações recorrentes e idade habitual. Aguarde a frequência prevista das mensagens de referência.
2. **Interrompa somente o caminho das correções.** Pause o cliente ou a ponte e marque a última observação válida. Mantenha receptor e captura ativos e deixe a base e a antena no lugar. Defina uma duração máxima segura e retome no limite. Se a qualidade ficar em `4`, anote.
3. **Restaure o mesmo fluxo ao vivo.** Descarte quadros velhos na fila. Marque a primeira observação recente e o primeiro retorno sustentado a `4`, se ocorrer. Repita sem mudar a montagem. A solução pode voltar direto a fixa, passar por flutuante, ficar flutuante ou continuar no mesmo estado.

**Simulação por software.** A entrada contém eventos sintéticos com tipos RTCM, sem quadros de um enlace real, entrada do UM980 ou captura de campo. O simulador registra `1005` e `1074` nos segundos 0 e 9, apenas `1074` nos outros segundos ativos e nada do 4 ao 8. Cada observação chega 0.4 segundo após a época.

O modelo passa a **flutuante** quando a observação tem 3 segundos e a **posicionamento autônomo** aos 5. Após três observações seguidas na retomada, restaura a solução **fixa**. Os ajustes são do simulador. No UM980, as transições dependem de firmware, configuração e condições. A seção 4.44 documenta uma idade máxima configurável para dados RTK. Confira a disponibilidade para sua versão, anote o ajuste e mantenha-o durante o teste.

| Tempo (s) | Eventos por tipo RTCM | Idade (s) | Qualidade GGA |
| --- | --- | --- | --- |
| 3 | `1074` | 0.4 | `4` |
| 6 | Nenhum | 3.4 | `5` |
| 8 | Nenhum | 0 | `1` |
| 9 | `1005`, `1074` | 0.4 | `5` |
| 11 | `1074` | 0.4 | `4` |

No segundo 6, ausência de quadros e idade crescente indicam **falta de correções novas**. No segundo 8, zero indica que o modelo não usa correções. No segundo 9, a idade cai, mas a solução continua flutuante. A qualidade GGA, sozinha, esconde a diferença entre interrupção e retomada.

## Decida o que mudar e confirme o resultado

**Na equipe fictícia, o cliente permanece conectado.** No lado de entrada da ponte chegam épocas atualizadas e quadros válidos. Na entrada do UM980, não chegam observações novas, a idade aumenta e GGA continua flutuante. A equipe constata que a ponte reconectou em outra porta serial. Seleciona o destino correto. No rover, as épocas voltam a avançar, a idade informada retorna à faixa já verificada e a qualidade GGA se mantém em `4`. A antena fica no lugar.

- **Não chegam quadros válidos novos.** Compare entrada e saída da ponte com a entrada do receptor. Se a ponte vê observações novas, confira porta, taxa em baud e conexão. Se não vê, examine cliente, servidor, ponto de montagem ou o rádio. Com VRS, confira GGA atualizado quando exigido.
- **Chegam quadros, mas a idade fica alta ou marca zero sem fixo.** Confira avanço das épocas, estação, coordenadas, tipos e sinais comuns. Teste outro ponto que sirva ao local mantendo antena e ajustes. Mude uma coisa por vez.
- **O receptor usa correções recentes, mas continua flutuante.** Compare satélites e sinais comuns. Teste sob céu aberto longe de refletores. Examine a montagem, o cabo e as bandas da antena. Considere a cobertura e a distância à base física. Os efeitos atmosféricos se parecem menos a maior distância. Reflexões prejudicam a fase até perto da base. [Erros de RTK segundo a ESA](https://gssc.esa.int/navipedia/index.php/RTK_Fundamentals)

**Volte ao marco conhecido.** Com uma mudança isolada, compare os três registros e a posição no sistema de coordenadas do projeto. Confira altura da antena e tolerância. Para trabalho importante, repita depois de uma inicialização independente em momento adequado. Fixo indica uma solução inteira. O marco serve para verificar a posição. No caso fictício, os limites são 3 cm na horizontal e 5 cm na vertical. Com uma nova inicialização, a qualidade GGA volta a permanecer em `4` e a comparação no marco atende aos dois limites. Registre a porta correta, a retomada de observações atuais e a comparação no marco. [Diretrizes de campo NOAA NGS para GNSS de base única](https://www.ngs.noaa.gov/PUBS_LIB/NGSRealTimeUserGuidelines.v2.1.pdf)

Se o corte vem da sua própria base, consulte o [guia da estação ESP32 e UM980 (em inglês)](https://simeononsecurity.com/guides/budget-diy-gps-gnss-base-station-setup-esp32-um980/) para verificar a saída de correções e a ligação ao servidor.
