---
title: "如何用 Docker 运行 Honeygain"
draft: false
toc: true
date: 2023-06-01
lastmod: 2026-12-31
description: "在 Docker 中运行 Honeygain，查看设备限制，确认设备注册并停止共享。"
tags: ["Honeygain", "Docker", "网络共享", "住宅 IP", "带宽"]
cover: "/img/cover/An_animated_illustration_depicting_a_person_connecting_their_internet.webp"
coverAlt: "插图描绘了一个人把互联网路由器连到一摞纸币上。"
coverCaption: ""
---

Honeygain 将你的互联网连接共享给其客户，并按符合条件的流量向你的账户计入收益。收益随所在地区的需求变化。使用官方 Docker 镜像启动一个容器，检查 Honeygain 是否已注册该设备，并按需停止共享。 [Honeygain 收益为何变化](https://support.honeygain.com/hc/en-us/articles/30688325839644-Why-do-my-earnings-change)

{{< section-alias "install-honey-gain通过分享你的互联网赚取被动收入" "raspberry-pi-的替代说明" >}}

## 支持的平台和设备限制

Honeygain 官方镜像以 Linux 容器运行。`latest` 标签列出了 `linux/amd64`、`linux/386`、`linux/arm64` 和 `linux/arm/v7`。拉取镜像前，请检查 Docker 主机的架构。在 Windows 或 macOS 上，使用 Docker Desktop 的 Linux 容器模式。若使用 Raspberry Pi，请同时检查主板架构和已安装的操作系统架构。 [官方镜像](https://hub.docker.com/r/honeygain/honeygain) · [已发布的镜像标签](https://hub.docker.com/r/honeygain/honeygain/tags)

Honeygain 允许**每个公网 IP 地址有一台正在共享的设备**，并且**每个账户最多允许 10 台设备同时共享**。使用同一连接的容器和应用共用这一限制。请只在你有权共享的连接上运行 Honeygain。 [Honeygain 设备限制](https://support.honeygain.com/hc/en-us/articles/30688346556956-How-many-devices-can-I-use-and-how-do-I-manage-them)

{{< section-alias "创建-honey-gain-账户" >}}

## 创建 Honeygain 账户

如果还没有账户，请创建一个。容器需要账户邮箱和 Honeygain 密码。如果你通过 Google 或 Facebook 注册，请先按 Honeygain 的密码重置流程设置密码。 [通过我们的推荐链接注册](https://r.honeygain.me/HONEY9149D) · [Honeygain 密码重置说明](https://support.honeygain.com/hc/en-us/articles/30688479726876-Can-t-log-in-Reset-your-password-or-use-social-login)

## 安装 Docker

在 Linux 上安装 Docker Engine，或在受支持的 Windows 或 macOS 主机上安装 Docker Desktop。拉取镜像，并在接受条款前阅读条款。 [Docker 安装说明](https://docs.docker.com/get-started/get-docker/) · [在 Docker 中设置 Honeygain](https://support.honeygain.com/hc/en-us/articles/30688479267868-How-to-run-Honeygain-on-Docker)

```bash
docker pull honeygain/honeygain
docker run --rm honeygain/honeygain -tou-get
```

{{< section-alias "安装-docker-容器" "视频教程" >}}

## 启动容器

如果你接受条款，请在 Bash 中运行下面的代码。把 `ACCOUNT_EMAIL` 替换为你的邮箱，把 `DEVICE_NAME` 替换为账户内其他设备未使用的名称。在不回显输入的提示处输入 Honeygain 密码。此示例在后台运行，不会自动重启。

```bash
(
  IFS= read -r -s -p 'Honeygain: ' HG_PASSWORD || exit 1
  printf '\n'
  docker run --detach --name honeygain honeygain/honeygain \
    -tou-accept -email 'ACCOUNT_EMAIL' -pass "$HG_PASSWORD" -device 'DEVICE_NAME'
)
```

输入提示不回显密码，输入的命令中也不包含密码原文。Docker 仍会将应用程序参数保存在容器配置中。有权通过 Docker 检查此容器的人也有权读取这些参数。请为 Honeygain 使用专用密码，并选择可信的 Docker 主机。不要在脚本、截图或支持工单中包含凭据或未脱敏的检查输出。 [Docker 检查命令文档](https://docs.docker.com/engine/cli/formatting/)

## 确认设备已注册

```bash
docker ps --filter 'name=^/honeygain$'
```

检查状态是否显示 `Up`（运行中）。登录 Honeygain 控制面板，在设备列表中查找你为 `DEVICE_NAME` 输入的设备名称。Docker 容器正在运行并不代表设备已注册。如果列表中没有该设备，请在本地查看容器日志，检查是否存在登录或网络错误。如果 Honeygain 显示 `Network overused`（网络使用超限），请先停止同一公网 IP 上另一台正在共享的 Honeygain 设备，再试一次。 [Honeygain 控制面板](https://dashboard.honeygain.com/) · [解决网络使用超限问题](https://support.honeygain.com/hc/en-us/articles/30688404694428-Error-Network-overused)

```bash
docker logs --tail 50 honeygain
```

{{< section-alias "结论" >}}

## 停止共享

停止容器，然后重新运行上面的状态检查。运行中的容器列表里应不再显示 Honeygain 对应的条目。

```bash
docker stop honeygain
docker ps --filter 'name=^/honeygain$'
```

如果以后不再使用这套配置，请移除已停止的容器，以清除其保存的配置。设备停用 14 天后，Honeygain 会将其从控制面板移除。 [在 Docker 中管理 Honeygain](https://support.honeygain.com/hc/en-us/articles/30688479267868-How-to-run-Honeygain-on-Docker) · [设备移除政策](https://support.honeygain.com/hc/en-us/articles/30688346556956-How-many-devices-can-I-use-and-how-do-I-manage-them)

```bash
docker rm honeygain
```

[如何保护网络共享应用](https://simeononsecurity.com/other/how-to-secure-internet-sharing-applications/)
