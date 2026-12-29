---
title: "A estação USB-C carrega o notebook, mas o monitor fica sem imagem"
date: 2026-12-29
lastmod: 2026-12-29
toc: true
draft: true
description: "Verifique a carga, os dados USB e o vídeo separadamente se a estação USB-C carregar o notebook e o monitor ficar sem imagem."
genre: ["Hardware de computadores"]
tags: ["USB-C", "Estações de acoplamento", "Monitores externos", "DisplayPort Alt Mode"]
cover: "/img/cover/usb-c-dock-monitor-not-working.webp"
coverAlt: "Ilustração de um notebook conectado a uma estação USB-C e a um monitor externo sem imagem"
coverCaption: ""
---

Maya liga seu notebook Windows à estação USB-C, que tem fonte própria, com um cabo de reposição. O ícone da bateria indica carga. O teclado funciona. O monitor HDMI mostra **Sem sinal**. O cabo encaixa e cumpre duas funções. A estação quebrou? Comece pelo cabo original. Se a imagem aparecer com o original, sumir com o substituto e voltar com o original, a falha acompanha o substituto nessa configuração.

A mesa de Maya é um exemplo fictício. A tabela foi preenchida com os resultados de um modelo de software executado sem conexão. Use a mesma sequência para distinguir uma falha no cabo de um problema no monitor, na porta ou no modo de exibição.

## Confira o caminho do sinal antes de trocar o cabo

Maya mantém apenas um monitor. Ela identifica a porta USB-C usada no notebook, a porta da estação destinada ao computador, a saída HDMI da estação e a entrada HDMI 1 do monitor. O manual do notebook informa que a porta aceita o **modo alternativo DisplayPort**. O da estação informa que a saída HDMI usa DisplayPort nativo recebido por USB-C. A fonte da estação permanece conectada.

O caminho é **porta de vídeo USB-C do notebook → cabo para a estação → saída HDMI da estação → cabo HDMI → entrada HDMI 1 do monitor**. Só muda o cabo entre notebook e estação. Outra porta USB-C da estação pode servir para acessórios ou alimentação. Outra porta do notebook pode ter funções diferentes. Identifique as portas nos manuais. A Microsoft menciona o modo alternativo da porta e a capacidade do cabo nas orientações sobre conexão de vídeo limitada. [Guia da Microsoft para problemas com USB-C](https://support.microsoft.com/en-us/windows/fix-usb-c-problems-in-windows-f4e0e529-74f5-cdae-3194-43743f30eed2)

Antes de atribuir a falha ao cabo, Maya seleciona HDMI 1. Com o mesmo cabo HDMI e a mesma entrada, testa uma fonte HDMI que funciona e verifica se a imagem fica estável. Se o monitor continuar sem imagem, testa outro cabo HDMI ou outra entrada. A fonte independente confirma esse trecho no modo testado. Ainda é necessário verificar a conversão da estação e a ligação ao notebook. [Etapas da Microsoft para um só monitor](https://support.microsoft.com/en-us/windows/hardware/display-graphics/troubleshoot-external-monitor-connections-in-windows)

## Verifique três funções na mesma conexão

Maya faz verificações separadas porque três mecanismos compartilham um conector. **USB Power Delivery (USB PD)** regula o que a estação oferece e o notebook solicita. O indicador de bateria só mostra se o notebook está carregando naquele momento. Maya desconecta o carregador separado e começa abaixo do limite de carga configurado. O teclado verifica a comunicação USB básica. A digitação aparecer na tela não comprova uma conexão SuperSpeed.

A imagem depende do modo alternativo DisplayPort nesse arranjo. Ele transmite vídeo nativo em linhas de alta velocidade que faltam num cabo para dados USB 2.0 e carga. A potência indicada no cabo não comprova essas linhas. [Visão geral do Power Delivery da USB-IF](https://www.usb.org/usb-charger-pd) · [Perguntas da VESA sobre DisplayPort por USB-C](https://www.displayport.org/faq/) · [Especificação da USB-IF para cabos e conectores Type-C, versão 2.5](https://www.usb.org/document-library/usb-type-cr-cable-and-connector-specification-release-24)

Maya confere no manual se a estação aceita USB 2.0 na conexão com o notebook. Depois identifica os dois cabos:

- **A:** O cabo original com todas as funções, que dá imagem no teste inicial.
- **B:** O cabo substituto especificado só para dados USB 2.0 e carga, sem vídeo.

1. **Comece com A.** Deixe um monitor conectado. Pressione **Windows + P** e selecione **Estender**. Se o monitor estiver disponível, escolha resolução e frequência compatíveis com a estação e o monitor, como 1920 × 1080 a 60 Hz. Confirme a imagem. Se A nunca der imagem, vá para os casos de falha abaixo.
2. **Registre três resultados.** Veja o indicador de carga. Digite uma linha em um editor com o teclado com fio conectado à estação. Mova uma janela para o monitor externo e confirme a imagem.
3. **Troque só o cabo do notebook.** Substitua A por B e repita as três verificações sem mexer na entrada do monitor ou no cabo HDMI. Reconecte A e repita. Se o Windows mudar o modo de projeção ao reconectar, selecione **Estender** de novo e anote a mudança.

## Interprete o resultado A/B/A

**Simulação por software.** No modelo, a estação oferece 65 W e o notebook indica carga a partir de 45 W. A tem limite de 100 W, dados USB e linhas DisplayPort. B tem limite de 60 W e dados USB 2.0, sem essas linhas. A potência disponível é o menor valor entre o que a estação oferece e o limite do cabo. As etapas dão 65 W, 60 W e 65 W. São limites calculados no modelo. A simulação foi executada só em software, sem notebook, estação ou monitor conectados.

| Cabo para o notebook | Carga | Dados USB | Vídeo |
| --- | --- | --- | --- |
| A, fornecido | Sim | Digitação reconhecida | Imagem |
| B, USB 2.0 | Sim | Digitação reconhecida | Sem sinal |
| A, reconectado | Sim | Digitação reconhecida | Imagem |

**Ensaio de controle.** Com B limitado a 15 W no modelo, a carga passa a Não. O teclado continua funcionando e o monitor segue sem sinal. Só a potência disponível muda. Em um equipamento real, registre separadamente como a carga se comporta com baixa potência. A negociação, o estado da bateria e o uso do notebook influenciam o indicador.

A última etapa com A importa. A primeira dá uma referência. A perda do vídeo com B enquanto o teclado funciona aponta para o caminho do vídeo. O último A restaura a imagem sem trocar outro componente. O cabo substituto não serve para essa ligação. A especificação de apenas USB 2.0 explica por quê. Se um cabo desconhecido der o mesmo resultado, confira a categoria e o estado para saber se ele não tem vídeo ou está com defeito.

Se o último A falhar, volte a uma referência estável antes de culpar B. Reconecte A, confirme a entrada e o modo de projeção, e repita a prova inicial. Se B também derrubar o teclado, confira se a estação aceita uma conexão USB 2.0 com o notebook e se o mesmo teclado ainda funciona com A. Se ambas as falhas seguirem B, a troca identifica a conexão que falhou. Consulte as especificações do cabo e da estação para atribuir a perda de vídeo à falta de linhas DisplayPort.

## Siga o caminho indicado pelos resultados

### A nunca dá imagem

Repita o teste com uma fonte HDMI independente. Se funcionar, reconecte a estação com A e confirme as portas usadas. Abra **Configurações → Sistema → Tela → Várias telas → Detectar**. Se o Windows listar o monitor, selecione **Estender** e tente um modo de referência compatível. Se o monitor não aparecer, teste uma saída de vídeo funcional do notebook ou ligue a estação a outro computador cujo manual confirme o modo de vídeo necessário. Mude um item por tentativa. Se antes funcionava, consulte depois as instruções do fabricante para gráficos e estação. [Passos da Microsoft para detectar uma tela](https://support.microsoft.com/en-us/windows/how-to-use-multiple-monitors-in-windows-329c6962-5a4d-b481-7baa-bec9671f728a)

Antes de mudar software, confira o que a estação exige. A de Maya usa **modo alternativo DisplayPort nativo**. Uma saída **DisplayLink** usa gráficos por USB e depende de software compatível no computador. Consulte o driver e os sistemas compatíveis com o modelo. Algumas estações usam caminhos distintos em portas diferentes. Uma estação **Thunderbolt ou USB4** transporta vídeo por túnel quando há suporte. Confira a porta, o cabo e a estação, incluindo qualquer modo alternativo documentado para um computador com USB-C comum. Identifique a saída para interpretar os resultados A/B/A. [Gráficos DisplayLink da Synaptics](https://www.synaptics.com/products/displaylink-graphics) · [Visão geral do USB4 da USB-IF](https://www.usb.org/usb4) · [Introdução da Intel ao Thunderbolt 4](https://www.intel.com/content/www/us/en/architecture-and-technology/thunderbolt/thunderbolt-4-vs-usb-c.html)

### Há imagem no modo de referência, mas ela cai no modo desejado

Mantenha o cabo funcional e um monitor. Mude resolução e frequência uma de cada vez. No Windows, selecione o monitor em **Configurações → Sistema → Tela → Tela avançada** antes de mudar a frequência. Se perder a imagem ou não encontrar o modo, volte à última opção estável. Verifique os limites da estação para o modo de vídeo do notebook e para a saída HDMI. Depois veja os limites da entrada do monitor e a categoria do cabo.

A certificação Premium High Speed HDMI cobre funções como 4K a 60 Hz. Para 4K a 120 Hz, verifique a compatibilidade de cada trecho, inclusive se o trecho HDMI pede um cabo Ultra High Speed HDMI. Se a cadeia funciona em 1080p e falha só acima, investigue a capacidade e a estabilidade da ligação. [Passos da Microsoft para ajustar a frequência](https://support.microsoft.com/en-us/windows/change-the-refresh-rate-on-your-monitor-in-windows-c8ea729e-0678-015c-c415-f806f04aae5a) · [Certificação de cabos HDMI](https://www.hdmi.org/spec/premiumcable) · [Cabo Ultra High Speed HDMI](https://www.hdmi.org/spec21sub/ultrahighspeedcable)

## Confirme a solução antes de adicionar periféricos

Maya guarda A para vídeo. Se precisar de um cabo de reserva, procura suporte explícito a vídeo e a potência exigida pelo notebook e pela estação. Confirma que o Windows lista o monitor, move uma janela para a tela com a resolução e a frequência desejadas e repete ao reconectar a estação. Depois adiciona os periféricos um por vez. O A/B/A mostra qual cabo retirar do uso com vídeo e dá uma referência caso o problema volte.

[Entenda as diferenças entre padrões e portas USB](/articles/usb-standards-and-ports_-a-users-guide/).
