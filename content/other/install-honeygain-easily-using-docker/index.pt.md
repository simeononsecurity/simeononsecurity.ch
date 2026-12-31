---
title: "Como executar o Honeygain com Docker"
draft: false
toc: true
date: 2023-06-01
lastmod: 2026-12-31
description: "Execute o Honeygain com Docker. Confira os limites de dispositivos, confirme o cadastro e pare de compartilhar."
tags: ["Honeygain", "Docker", "compartilhamento de internet", "IP residencial", "largura de banda"]
cover: "/img/cover/An_animated_illustration_depicting_a_person_connecting_their_internet.webp"
coverAlt: "Ilustração de uma pessoa que conecta um roteador de internet a uma pilha de dinheiro."
coverCaption: ""
---

O Honeygain compartilha sua conexão de internet com os clientes do serviço e credita na sua conta o valor correspondente ao tráfego elegível. Os ganhos variam conforme a demanda na sua região. Use a imagem oficial do Docker para iniciar um único contêiner, verificar se o Honeygain cadastrou o dispositivo e parar de compartilhar a conexão quando quiser. [Por que os ganhos no Honeygain variam](https://support.honeygain.com/hc/en-us/articles/30688325839644-Why-do-my-earnings-change)

{{< section-alias "instale-honey-gain-ganhe-renda-passiva-compartilhando-sua-internet" "instruções-alternativas-para-raspberry-pi" >}}

## Plataformas compatíveis e limites de dispositivos

A imagem oficial do Honeygain roda em contêineres Linux. A etiqueta `latest` lista `linux/amd64`, `linux/386`, `linux/arm64` e `linux/arm/v7`. Confira a arquitetura da máquina que executa o Docker antes de baixar a imagem. No Windows ou macOS, use o Docker Desktop com contêineres Linux. No Raspberry Pi, confira a arquitetura do sistema operacional instalado e a da placa. [Imagem oficial](https://hub.docker.com/r/honeygain/honeygain) · [Etiquetas publicadas da imagem](https://hub.docker.com/r/honeygain/honeygain/tags)

O Honeygain permite **um dispositivo compartilhando a conexão por endereço IP público** e **até 10 dispositivos compartilhando a conexão ao mesmo tempo por conta**. Contêineres e aplicativos na mesma conexão estão sujeitos ao mesmo limite. Execute o Honeygain apenas em uma conexão que você tem autorização para compartilhar. [Limites de dispositivos do Honeygain](https://support.honeygain.com/hc/en-us/articles/30688346556956-How-many-devices-can-I-use-and-how-do-I-manage-them)

{{< section-alias "crie-uma-conta-no-honey-gain" >}}

## Crie uma conta no Honeygain

Crie uma conta se ainda não tiver uma. O contêiner exige o e-mail da conta e uma senha do Honeygain. Se você se cadastrou com o Google ou o Facebook, defina primeiro uma senha pelo processo de redefinição do Honeygain. [Cadastre-se pelo nosso link de indicação](https://r.honeygain.me/HONEY9149D) · [Instruções para redefinir a senha do Honeygain](https://support.honeygain.com/hc/en-us/articles/30688479726876-Can-t-log-in-Reset-your-password-or-use-social-login)

## Instale o Docker

Instale o Docker Engine no Linux ou o Docker Desktop em uma máquina compatível com Windows ou macOS. Baixe a imagem e leia os termos antes de aceitá-los. [Instruções de instalação do Docker](https://docs.docker.com/get-started/get-docker/) · [Configuração do Honeygain com Docker](https://support.honeygain.com/hc/en-us/articles/30688479267868-How-to-run-Honeygain-on-Docker)

```bash
docker pull honeygain/honeygain
docker run --rm honeygain/honeygain -tou-get
```

{{< section-alias "instale-o-container-docker" "tutorial-em-vídeo" >}}

## Inicie o contêiner

Se você aceitar os termos, execute o bloco abaixo no Bash. Substitua `ACCOUNT_EMAIL` pelo seu e-mail e `DEVICE_NAME` por um nome que nenhum outro dispositivo da conta use. Digite sua senha do Honeygain quando o terminal solicitar. A senha não aparece na tela. Neste exemplo, o contêiner roda em segundo plano e não reinicia automaticamente.

```bash
(
  IFS= read -r -s -p 'Honeygain: ' HG_PASSWORD || exit 1
  printf '\n'
  docker run --detach --name honeygain honeygain/honeygain \
    -tou-accept -email 'ACCOUNT_EMAIL' -pass "$HG_PASSWORD" -device 'DEVICE_NAME'
)
```

A entrada oculta evita que a senha apareça no comando que você digita. O Docker armazena os argumentos do aplicativo na configuração do contêiner. Quem tem acesso para inspecionar esse contêiner com o Docker tem acesso a esses argumentos. Use uma senha exclusiva para o Honeygain e execute o Docker em uma máquina confiável. Evite incluir credenciais ou resultados de inspeção que exponham dados confidenciais em scripts, capturas de tela e chamados de suporte. [Documentação sobre inspeção no Docker](https://docs.docker.com/engine/cli/formatting/)

## Confirme o cadastro do dispositivo

```bash
docker ps --filter 'name=^/honeygain$'
```

Verifique se o estado `Up` (em execução) aparece. Entre no painel do Honeygain e procure na lista de dispositivos o nome que você informou para `DEVICE_NAME`. Um contêiner Docker em execução não confirma por si só o cadastro do dispositivo. Se o dispositivo não aparecer, confira localmente os registros do contêiner para identificar erros de acesso à conta ou de rede. Se o Honeygain exibir `Network overused` (uso excessivo da rede), pare o outro dispositivo Honeygain que compartilha o mesmo IP público antes de tentar novamente. [Painel do Honeygain](https://dashboard.honeygain.com/) · [Ajuda sobre uso excessivo da rede](https://support.honeygain.com/hc/en-us/articles/30688404694428-Error-Network-overused)

```bash
docker logs --tail 50 honeygain
```

{{< section-alias "conclusão" >}}

## Pare de compartilhar a conexão

Pare o contêiner e repita a verificação de estado acima. A lista de contêineres em execução não deve exibir nenhuma linha do Honeygain.

```bash
docker stop honeygain
docker ps --filter 'name=^/honeygain$'
```

Se você não precisar mais dessa instalação, remova o contêiner parado para descartar a configuração salva. O Honeygain remove os dispositivos inativos do painel após 14 dias. [Gerenciamento do Honeygain com Docker](https://support.honeygain.com/hc/en-us/articles/30688479267868-How-to-run-Honeygain-on-Docker) · [Política de remoção de dispositivos](https://support.honeygain.com/hc/en-us/articles/30688346556956-How-many-devices-can-I-use-and-how-do-I-manage-them)

```bash
docker rm honeygain
```

[Como proteger aplicativos que compartilham a conexão de internet](https://simeononsecurity.com/other/how-to-secure-internet-sharing-applications/)
