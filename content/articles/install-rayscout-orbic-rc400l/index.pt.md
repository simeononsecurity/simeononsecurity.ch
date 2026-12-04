---
title: "Instalar o RayScout em um Orbic RC400L com acesso USB autorizado"
date: 2026-12-03
lastmod: 2026-12-03
toc: true
draft: false
description: "Execute a demonstração do RayScout ou instale o hub em um Orbic RC400L com acesso administrativo USB autorizado."
genre: ["Segurança sem fio", "Privacidade", "Diagnóstico de rede"]
tags: ["RayScout", "Orbic RC400L", "Rayhunter", "Android Debug Bridge", "instalação"]
cover: "/img/cover/install-rayscout-orbic-rc400l.webp"
coverAlt: "Ilustração editorial de um hotspot compacto conectado a um laptop por USB."
coverCaption: ""
---

Instale o RayScout copiando o hub ARMv7 do projeto para um Orbic RC400L cuja **sessão de depuração USB existente já tenha acesso de administrador**. Inicie o hub em primeiro plano e abra o painel pelo encaminhamento USB. Em um Orbic de fábrica ou dispositivo sem acesso administrativo existente, comece pela demonstração para computador abaixo. Você verá a mesma interface com observações simuladas.

Este guia acompanha a versão **v1.0.1**. Os executáveis para computador são instaladores dos respectivos sistemas operacionais. O arquivo separado `rayscout-linux-armv7` é o binário do hub usado aqui. O instalador e o README marcado com a tag diferem nas opções de menu, e o instalador de rede depende de uma rota privilegiada de acesso ao dispositivo. O procedimento de cópia direta abaixo usa sua sessão USB existente. Ele foi conferido com o código-fonte marcado com a tag. A execução no dispositivo ainda não foi verificada. [Versão RayScout v1.0.1](https://github.com/anubisdarkwatch/RayScout/releases/tag/v1.0.1)

## Confira o dispositivo e baixe os arquivos

1. Leia a etiqueta do hardware. Use um **Orbic RC400L** com EFF Rayhunter funcionando. Um RC400LX semelhante ou outro dispositivo compatível com Rayhunter exige evidências próprias de compatibilidade. [Requisitos de hardware do RayScout](https://github.com/anubisdarkwatch/RayScout/tree/v1.0.1#hardware-capabilities)
2. Exporte as gravações do Rayhunter de que precisa e salve-as fora do hotspot. Carregue o dispositivo e conecte-o a um computador com Android Debug Bridge (ADB) usando um cabo USB com transferência de dados. [Controles de gravação da EFF](https://efforg.github.io/rayhunter/using-rayhunter.html#the-web-ui) · [Documentação do Android Debug Bridge](https://developer.android.com/tools/adb)
3. Baixe `rayscout-linux-armv7` da versão marcada com a tag e [`rules.json` da mesma tag](https://raw.githubusercontent.com/anubisdarkwatch/RayScout/v1.0.1/rules.json). Calcule o SHA-256 do binário com `shasum -a 256 rayscout-linux-armv7` no macOS, `sha256sum rayscout-linux-armv7` no Linux ou `Get-FileHash rayscout-linux-armv7 -Algorithm SHA256` no PowerShell. Compare o valor completo ao `digest` do arquivo ARMv7 nos [metadados da versão GitHub v1.0.1](https://api.github.com/repos/anubisdarkwatch/RayScout/releases/tags/v1.0.1). Se os valores coincidirem, o download corresponde ao arquivo publicado.

## Transfira e inicie o hub por USB

No computador, confira a sessão USB. Para este procedimento, conecte somente o Orbic. Continue quando o ADB listar o dispositivo esperado como `device` e o shell existente informar `uid=0`. Se o ADB mostrar `unauthorized` ou o shell retornar outro ID de usuário, pare antes de copiar os arquivos. [Documentação do ADB sobre dispositivos e shell](https://developer.android.com/tools/adb)

```sh
adb devices -l
adb shell id
```

Na pasta com os dois arquivos baixados, salve o conteúdo a seguir como `config.json`. Os dois listeners ficam vinculados à interface loopback do dispositivo. O exemplo usa um diretório de dados próprio e mantém o encaminhamento de GPS desativado enquanto você confere o painel.

```json
{
  "listen_addr": "127.0.0.1:8090",
  "nmea_listen_addr": "127.0.0.1:10110",
  "data_dir": "/data/rayscout-local/data",
  "rules_path": "/data/rayscout-local/rules.json",
  "cell_baseline_path": "/data/rayscout-local/cell_baseline.csv",
  "rayhunter_forward_gps": false
}
```

Crie um novo diretório de preparação. Estas etapas instalam uma cópia separada do binário e mantêm intactas as configurações de inicialização e do firewall. [Código-fonte da configuração do RayScout](https://github.com/anubisdarkwatch/RayScout/blob/v1.0.1/orbic-hub/internal/config/config.go)

```sh
adb shell 'mkdir /data/rayscout-local && chmod 700 /data/rayscout-local && echo "Staging directory created"'
```

Continue somente se o ADB imprimir **Staging directory created**. Execute os comandos abaixo na ordem e pare se uma transferência ou alteração de permissões falhar.

```sh
adb push rayscout-linux-armv7 /data/rayscout-local/rayscout
adb push rules.json /data/rayscout-local/rules.json
adb push config.json /data/rayscout-local/config.json
adb shell chmod 700 /data/rayscout-local/rayscout
adb shell
```

No shell do Orbic, inicie o hub em primeiro plano.

```sh
/data/rayscout-local/rayscout -config /data/rayscout-local/config.json
```

Deixe esse terminal aberto. Em outro terminal, configure o encaminhamento para o computador. A opção `--no-rebind` impede o ADB de substituir um encaminhamento já existente na porta do computador. [Referência de comandos do ADB](https://android.googlesource.com/platform/packages/modules/adb/+/refs/heads/main/docs/user/adb.1.md)

```sh
adb forward --no-rebind tcp:8090 tcp:8090
```

Quando o encaminhamento funcionar, abra **`http://127.0.0.1:8090`** no computador conectado. Se o ADB indicar conflito, pare e confira o mapeamento existente. Verifique se o painel carrega e mostra o estado do Rayhunter. Compare-o ao painel do Rayhunter pela rede Wi-Fi do hotspot. Uma nova observação do seu próprio ponto de acesso testa o caminho de coleta. Aguarde a atualização dos coletores e use o registro em primeiro plano para diagnosticar problemas.

Ao terminar, pressione **Ctrl+C** no terminal em que o RayScout está rodando. Se criou o encaminhamento acima, remova-o com `adb forward --remove tcp:8090`. Os arquivos preparados e qualquer sessão salva ficam em `/data/rayscout-local`. Com este procedimento, você inicia o hub manualmente após reiniciar. Uma instalação configurada para acesso por Wi-Fi usa **`http://192.168.1.1:8090`** por padrão. Esta configuração USB usa o endereço encaminhado do computador. [Código-fonte de inicialização do RayScout](https://github.com/anubisdarkwatch/RayScout/blob/v1.0.1/orbic-hub/cmd/rayscout/main.go) · [Documentação do painel RayScout](https://github.com/anubisdarkwatch/RayScout/tree/v1.0.1#accessing-the-dashboard-pc-vs-phone)

## Experimente o painel sem um Orbic

No macOS ou Linux, instale uma toolchain Go compatível. O módulo exige pelo menos Go 1.22. Baixe e extraia o código-fonte v1.0.1 em um diretório novo, entre em `orbic-hub` e compile o executável do hub. Use uma configuração separada para que a demonstração mantenha HTTP, entrada GPS e arquivos de sessão localmente. [Instalar Go](https://go.dev/doc/install) · [Módulo RayScout](https://github.com/anubisdarkwatch/RayScout/blob/v1.0.1/orbic-hub/go.mod)

```sh
go build -o ./rayscout-demo ./cmd/rayscout
cat > demo-config.json <<'EOF'
{
  "listen_addr": "127.0.0.1:8090",
  "nmea_listen_addr": "127.0.0.1:10110",
  "data_dir": "./demo-data",
  "rayhunter_forward_gps": false
}
EOF
./rayscout-demo -demo -config ./demo-config.json -rules ../rules.json
```

Abra **`http://127.0.0.1:8090`** e aguarde as observações simuladas. Um teste em um Mac com Apple Silicon confirmou o painel de demonstração e as observações de exemplo. O código-fonte marcado com a tag v1.0.1 informa internamente `1.0.0`; identifique o download pela tag ou pelo digest publicado. Pare a demonstração com **Ctrl+C**. [Inicialização da demonstração RayScout](https://github.com/anubisdarkwatch/RayScout/blob/v1.0.1/orbic-hub/cmd/rayscout/main.go)

## Comece pelo hardware adequado

A STS Collective oferece [unidades Orbic preparadas com seletor de firmware](https://stscollective.com/discount/SIMEONONSECURITY?redirect=%2Fproducts%2Forbic-rc400l-rayhunter-firmware-condition). Procure RayScout quando o anúncio incluir DagShell. Se você pretende instalar o hub por conta própria, confirme a etiqueta RC400L e o acesso administrativo USB existente antes de fazer o pedido. Use **SIMEONONSECURITY** para obter até 20% de desconto em itens elegíveis.

Leia [o que o RayScout adiciona ao Rayhunter](/articles/rayscout-orbic-rc400l-rf-monitoring/) antes de adicionar sensores ou exportações. Use o [guia do laboratório de privacidade do Orbic](/articles/orbic-rc400l-rayhunter-dagshell-rayscout-privacy-lab/) para conferir os três serviços ou o [guia de solução de problemas do Rayhunter](/articles/advanced-rayhunter-techniques-troubleshooting-2026/) para diagnosticar gravações e o dispositivo.
