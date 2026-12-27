---
title: "Como minerar NEB no Linux com uma GPU NVIDIA e a Suprnova"
date: 2026-11-28
lastmod: 2026-12-27
toc: true
draft: false
description: "Minere NEB no Linux com uma GPU NVIDIA. Compare endereços TLS, taxas e mínimos de pagamento de Suprnova, HeroMiners, 2Miners e LuckyPool."
genre: ["Mineração com GPU", "Linux"]
tags: ["mineração de NEB", "Neural Engine Byte", "Suprminer", "Suprnova", "RTX 3070", "pagamentos de pool"]
cover: "/img/cover/neb-gpu-pool-payout.webp"
coverAlt: "Três etapas da mineração de NEB em pool, desde uma contribuição da GPU até o crédito no pool e o pagamento na carteira."
coverCaption: ""
---

**Para minerar Neural Engine Byte (NEB) no Linux, informe ao Suprminer seu endereço público de recebimento de NEB e conecte-se à porta 7806 da Suprnova, destinada à mineração em pool via TLS.** O primeiro sinal de que a configuração funciona é uma contribuição aceita no minerador. O segundo é a presença de um worker associado ao mesmo endereço no pool. Três placas GeForce RTX 3070 passaram pelas duas verificações no nosso teste de novembro de 2026. O teste usou o Suprminer v1.9.63 antes da atualização da rede em dezembro. [Guia de configuração da Suprnova](https://neb.suprnova.cc/StartMining.html)

## Pontos principais

- Informe ao pool apenas seu **endereço público de recebimento**. Mantenha o arquivo criptografado da carteira e a senha no seu computador de confiança.
- Confirme que há **uma contribuição aceita em cada GPU selecionada** e confira o nome do worker na Suprnova.
- Compare os [endereços dos pools de NEB](#compare-neb-mining-pools) antes de escolher um pool de reserva.
- Acompanhe as recompensas **do saldo não confirmado ao saldo a pagar** antes de contabilizá-las como moedas disponíveis para gastar.

## Antes de começar

- **Hardware e tempo.** Este guia usa Linux x86-64 e uma NVIDIA RTX 3070. A versão do minerador indicada no guia é compatível com a série GTX 16 e com as séries RTX de 20 a 50. A recomendação é usar o driver NVIDIA 610 ou mais recente. Reserve cerca de 15 a 30 minutos para a configuração com o driver funcionando, além do tempo para obter contribuições aceitas e receber o pagamento. Você precisa de acesso a um shell e a diretórios com permissão de escrita para seu usuário. Execute o minerador como usuário comum.
- **Carteira e software.** O projeto NEB fornece a carteira. A Suprnova distribui o Suprminer separadamente. Guarde os dois downloads em diretórios diferentes para manter separados os arquivos de somas de verificação. [Versão da carteira NEB](https://github.com/SilasEigen/neb/releases/tag/v1.2.0) · [Versão do Suprminer usada abaixo](https://github.com/ocminer/suprminer/releases/tag/v1.9.120)
- **Seleção das placas.** Execute `nvidia-smi -L` e anote o UUID de cada GPU reservada para o teste. Antes de começar, interrompa as outras cargas de trabalho nessas placas. O exemplo de shell abaixo usa uma GPU. O pool aceita várias GPUs sob o mesmo worker. [Guia do Suprminer para NEB](https://github.com/ocminer/suprminer/blob/v1.9.120/docs/NEB_RELEASE_GUIDE.md)

## 1. Crie uma carteira e salve o endereço de recebimento

Em um computador de confiança, baixe o **pacote da carteira NEB 1.2.0** para seu sistema operacional. Para o pacote Linux, a versão publicada inclui uma chave de assinatura, uma lista assinada de somas de verificação e uma assinatura do arquivo compactado. Compare a impressão digital da chave com a indicada nas instruções da versão, verifique a assinatura e o arquivo compactado e, em seguida, extraia o pacote. A carteira e o minerador podem ficar em computadores diferentes. [Versão da carteira e instruções de verificação](https://github.com/SilasEigen/neb/blob/v1.2.0/README.md#releases)

A versão da carteira publicada para Linux x86-64 exige **glibc 2.34 ou mais recente**. Confira com `getconf GNU_LIBC_VERSION` no computador da carteira. Para Linux x86-64, coloque no mesmo diretório o arquivo compactado e os arquivos correspondentes `.sig` e `release-key.asc` da [versão NEB 1.2.0](https://github.com/SilasEigen/neb/releases/tag/v1.2.0). Primeiro, exiba a chave.

```bash
gpg --show-keys --with-fingerprint release-key.asc
```

Compare a impressão digital com **EBF3 A9A0 37BC D121 0464 2A30 D7FC 5241 9E25 BBC4**, indicada nas instruções da versão do projeto. Prossiga somente se forem idênticas. O procedimento a seguir verifica a assinatura destacada do arquivo compactado antes da extração.

```bash
wallet_archive=neb-1.2.0-linux-x86_64.tar.gz
gpg --import release-key.asc &&
  gpg --verify "$wallet_archive.sig" "$wallet_archive" &&
  tar -xzf "$wallet_archive"
```

No diretório extraído que contém `neb-wallet`, use um nome de arquivo ainda não utilizado para a carteira. O projeto documenta os comandos a seguir. Pule a criação se você já tiver uma carteira da rede principal do NEB.

```bash
umask 077
./neb-wallet --wallet wallet.txt new
./neb-wallet --wallet wallet.txt address
```

**Faça uma cópia de segurança do arquivo criptografado da carteira e da senha.** Copie para o equipamento de mineração apenas o endereço público que começa com `neb1`. A Suprnova usa esse endereço como sua conta. A senha de mineração `x` usada abaixo é um valor de preenchimento para o pool. [Documentação da carteira NEB](https://github.com/SilasEigen/neb/blob/v1.2.0/docs/testnet.md#wallet) · [Configuração da Suprnova](https://neb.suprnova.cc/StartMining.html)

## 2. Verifique o Suprminer e confira o conjunto de dados

Use **Suprminer v1.9.79 ou posterior** com NVIDIA na rede atual. A partir do bloco 30420, em 9 de dezembro de 2026, cada tentativa de mineração de NEB usa os dois modelos, Kepler e TESS. [Notas do Suprminer sobre a atualização da rede](https://github.com/ocminer/suprminer/releases/tag/v1.9.79)

Em um diretório vazio no equipamento de mineração, baixe `suprminer-1.9.120-linux-x86_64.tar.gz` da [página de download do Suprminer v1.9.120](https://github.com/ocminer/suprminer/releases/tag/v1.9.120). O hash abaixo vale **somente para esta compilação para Linux com NVIDIA**. Se a verificação falhar, pare antes de extrair o arquivo. Para outra versão, obtenha o hash do arquivo exato que você vai baixar. [Soma de verificação SHA-256 publicada](https://github.com/ocminer/suprminer/releases/download/v1.9.120/suprminer-1.9.120-linux-x86_64.tar.gz.sha256)

```bash
archive=suprminer-1.9.120-linux-x86_64.tar.gz
printf '%s  %s\n' \
  dfd8e43ec85fb52f838008e9ed9acb2d28e5f7f80bd1b03468758d0adfc16362 \
  "$archive" | sha256sum --check --strict - &&
  tar -xzf "$archive" &&
  cd suprminer-1.9.120
```

Defina o UUID da GPU com o valor exibido por `nvidia-smi -L`. No primeiro uso, o Suprminer v1.9.120 baixa e verifica `neb-datasets.bin`. Para uma instalação offline, copie o **conjunto de dados da rede principal, de 16.087.037 bytes**, para o diretório que contém o binário ou passe `--neb-dataset /path/to/neb-datasets.bin` como argumento. O autoteste compara os resultados da GPU com os resultados de referência da CPU para as duas cargas de trabalho e, em seguida, encerra a execução. [Lançamento do conjunto de dados](https://github.com/SilasEigen/neb/releases/tag/v1.0.1) · [Autoteste do minerador e opções de uso offline](https://github.com/ocminer/suprminer/blob/v1.9.120/docs/NEB_RELEASE_GUIDE.md)

```bash
export CUDA_VISIBLE_DEVICES='GPU-REPLACE-WITH-YOUR-UUID'
./suprminer-neptune -a neb -d 0 --neb-test
```

## 3. Conecte-se ao pool e verifique o worker

Substitua o endereço abaixo pelo seu endereço de recebimento e mantenha o sufixo `.rig01` para identificar o worker. Inicie o minerador em primeiro plano para ver os erros de conexão. **A porta 7806 usa mineração em pool com conexão criptografada. A porta 7807 seleciona a mineração solo**, que segue um padrão de pagamentos diferente. [Portas e configurações da Suprnova](https://neb.suprnova.cc/StartMining.html)

```bash
./suprminer-neptune -a neb -d 0 \
  -o stratum+ssl://neb.suprnova.cc:7806 \
  -u YOUR_NEB_ADDRESS.rig01 -p x
```

Aqui, `-a` seleciona NEB, `-d` seleciona a GPU visível, `-o` define o endereço de conexão do pool e `-u` informa o endereço de recebimento e o nome do worker. Se a execução com uma placa for bem-sucedida, a GPU 0 aparece aceitando trabalho, e o worker `rig01` aparece associado ao seu endereço.

No teste prático com três placas, disponibilizamos três UUIDs selecionados em uma lista separada por vírgulas em `CUDA_VISIBLE_DEVICES` e usamos `-d 0,1,2`. Esses números correspondem às posições na lista de GPUs visíveis, na mesma ordem. As três placas enviaram contribuições que foram aceitas. **Confira a contagem de contribuições aceitas de cada placa** e cole o endereço público *sem* o sufixo do worker no [painel de workers da Suprnova](https://neb.suprnova.cc/YourStats.html).

### Compare os pools de mineração de NEB {#compare-neb-mining-pools}

Escolha um servidor TLS próximo para mineração em grupo. Estes são os parâmetros publicados pelos operadores em 27 de dezembro de 2026. A conexão TLS foi estabelecida nas quatro portas de exemplo. O teste de novembro foi feito no Suprnova. A aceitação de contribuições e os pagamentos dos outros pools ainda exigem um teste de mineração.

| Pool | Endereço TLS para mineração em grupo | Taxa do pool | Pagamento mínimo em NEB |
|---|---|---|---|
| [Configuração do Suprnova](https://neb.suprnova.cc/StartMining.html) | `stratum+ssl://neb.suprnova.cc:7806` | 1% | 0.01 NEB |
| [Configuração do HeroMiners](https://neb.herominers.com/how-to-mine-neb/) | `stratum+ssl://us2.neb.herominers.com:1120` | 1% | 1 NEB |
| [Configuração do 2Miners](https://neb.2miners.com/help#servers-ssl) | `stratum+ssl://us-neb.2miners.com:19494` | 1% | [1 NEB](https://neb.2miners.com/) |
| [Configuração do LuckyPool](https://neb.luckypool.io/how-to-mine) | `stratum+ssl://eu.lproute.com:3370` | 1% | [1 NEB](https://luckypool.io/neb) |

O HeroMiners aceita seu endereço NEB como identificação, sem cadastro. Oferece mineração em grupo e solo, com pagamentos em NEB a cada hora quando o saldo disponível para pagamento chega a 1 NEB. Para comparar com a tabela, selecione a mineração em grupo. [Taxas e pagamentos do HeroMiners](https://neb.herominers.com/)

Para trocar de pool manualmente, pare o minerador e substitua o valor de `-o` pelo endereço TLS do pool de destino, se ele for compatível com Suprminer. Consulte o guia do pool para o formato do endereço, do sufixo do trabalhador e da senha. Se o operador indicar outro minerador, use uma versão compatível com a atualização de dezembro. Ao reiniciar, aguarde uma contribuição aceita no registro do minerador e procure seu endereço público no painel do novo pool. Cada pool mantém um saldo separado. Antes de trocar, confira se o saldo antigo atinge o mínimo de pagamento.

## 4. Acompanhe a primeira contribuição até o pagamento

Estas etapas de pagamento se aplicam ao Suprnova.

| O que você vê | O que verificar |
|---|---|
| **A contagem de contribuições aceitas sobe, mas o saldo continua vazio** | Cada contribuição registra o trabalho realizado. A Suprnova distribui recompensas quando o pool encontra blocos, pelo modelo de pagamento pelas últimas N contribuições (PPLNS). |
| **A taxa de hash difere dos resultados de novembro** | Antes do bloco 30420, Kepler e TESS rodavam em blocos alternados a velocidades diferentes. Compare testes com as mesmas regras de rede ou acompanhe os créditos ao longo de muitos blocos. |
| **O autoteste da GPU falha ou todas as contribuições são rejeitadas** | Verifique a GPU selecionada e o conjunto de dados. Leia a primeira divergência relatada antes de prosseguir. |
| **O saldo mostra NEB não confirmado** | A Suprnova lança o crédito de um bloco na primeira confirmação e libera esse crédito para pagamento ao atingir 101 confirmações. |
| **O saldo a pagar chega a 0.01 NEB** | Com as configurações padrão, verifique o próximo lote de pagamentos, processado de hora em hora em UTC. Os destinatários dividem a taxa da rede. |

A Suprnova informa uma **taxa de pool de 1%** e uma **taxa de desenvolvimento de 0% para NEB** no Suprminer. Durante a fase inicial do subsídio por bloco, 19 dos 20 NEB recém-emitidos por bloco vão para o minerador ou para o pool, e um vai para o projeto, conforme as regras de consenso. A Suprnova fica com as taxas das transações do bloco. [Taxas do pool, maturação dos créditos e condições de pagamento](https://neb.suprnova.cc/)

## Decida se vale a pena continuar minerando

Encerre um teste em primeiro plano com **Ctrl+C**. Registre os horários das observações, os saldos inicial e final, os pagamentos e o consumo de energia. Um medidor na tomada inclui o consumo das ventoinhas e as perdas da fonte de alimentação. Esses custos pesam mais quando a margem diária é pequena. Para um exemplo com os cálculos, veja [comparação da rentabilidade de NEB e Pearl em três RTX 3070](/articles/neb-vs-pearl-rtx-3070-mining-profitability/). Para mais contexto sobre Kepler e TESS, veja [o que a prova de treinamento do NEB produz](/articles/neb-blockchain-proof-of-training/).
