---
title: "How to Run Honeygain with Docker"
draft: false
toc: true
date: 2023-06-01
lastmod: 2026-12-31
description: "Run Honeygain in Docker. Check device limits, confirm registration, and stop sharing."
tags: ["Honeygain", "Docker", "internet sharing", "residential IP", "bandwidth"]
cover: "/img/cover/An_animated_illustration_depicting_a_person_connecting_their_internet.webp"
coverAlt: "Illustration of a person connecting an internet router to a stack of money."
coverCaption: ""
---

Honeygain shares your internet connection with its customers and credits your account for eligible traffic. Earnings vary with demand in your region. Use the official Docker image to start one container, check that Honeygain registered the device, and stop sharing when you choose. [Why Honeygain earnings change](https://support.honeygain.com/hc/en-us/articles/30688325839644-Why-do-my-earnings-change)

{{< section-alias "install-honey-gain-earn-passive-income-by-sharing-your-internet" "alternate-instructions-for-raspberry-pi" >}}

## Supported platforms and device limits

Honeygain's official image runs Linux containers. The `latest` tag lists `linux/amd64`, `linux/386`, `linux/arm64`, and `linux/arm/v7`. Check your Docker host's architecture before pulling the image. On Windows or macOS, use Docker Desktop with Linux containers. On a Raspberry Pi, check the installed OS architecture as well as the board. [Official image](https://hub.docker.com/r/honeygain/honeygain) · [Published image tags](https://hub.docker.com/r/honeygain/honeygain/tags)

Honeygain allows **one active sharing device per public IP address** and **up to 10 devices sharing at once per account**. Containers and apps on the same connection share the same limit. Run Honeygain only on a connection you have permission to share. [Honeygain device limits](https://support.honeygain.com/hc/en-us/articles/30688346556956-How-many-devices-can-I-use-and-how-do-I-manage-them)

{{< section-alias "create-a-honey-gain-account" >}}

## Create a Honeygain account

Create an account if you need one. The container requires your account email and a Honeygain password. If you signed up with Google or Facebook, set a password first using Honeygain's reset process. [Sign up through our referral link](https://r.honeygain.me/HONEY9149D) · [Honeygain password reset instructions](https://support.honeygain.com/hc/en-us/articles/30688479726876-Can-t-log-in-Reset-your-password-or-use-social-login)

## Install Docker

Install Docker Engine on Linux or Docker Desktop on a supported Windows or macOS host. Pull the image and read the terms before you accept them. [Docker installation instructions](https://docs.docker.com/get-started/get-docker/) · [Honeygain Docker setup](https://support.honeygain.com/hc/en-us/articles/30688479267868-How-to-run-Honeygain-on-Docker)

```bash
docker pull honeygain/honeygain
docker run --rm honeygain/honeygain -tou-get
```

{{< section-alias "install-the-docker-container" "video-tutorial" >}}

## Start the container

If you accept the terms, run the block below in Bash. Replace `ACCOUNT_EMAIL` with your email and `DEVICE_NAME` with a name unique among the devices on your account. Enter your Honeygain password at the hidden prompt. The example runs in the background without automatic restarts.

```bash
(
  IFS= read -r -s -p 'Honeygain: ' HG_PASSWORD || exit 1
  printf '\n'
  docker run --detach --name honeygain honeygain/honeygain \
    -tou-accept -email 'ACCOUNT_EMAIL' -pass "$HG_PASSWORD" -device 'DEVICE_NAME'
)
```

The hidden prompt keeps the literal password out of the command you type. Docker still stores the application arguments in the container configuration. Anyone with access to inspect the container through Docker has access to those arguments. Use a unique Honeygain password and a trusted Docker host. Keep credentials and unredacted inspection output out of scripts, screenshots, and support tickets. [Docker inspection documentation](https://docs.docker.com/engine/cli/formatting/)

## Confirm device registration

```bash
docker ps --filter 'name=^/honeygain$'
```

Check for an `Up` status. Sign in to the Honeygain dashboard and look for the name you entered for `DEVICE_NAME` in the device list. A running Docker container by itself does not confirm registration. If the device is missing, check the container logs locally for sign-in or network errors. If Honeygain reports `Network overused`, stop the other Honeygain device sharing the same public IP before trying again. [Honeygain dashboard](https://dashboard.honeygain.com/) · [Network overused help](https://support.honeygain.com/hc/en-us/articles/30688404694428-Error-Network-overused)

```bash
docker logs --tail 50 honeygain
```

{{< section-alias "conclusion" >}}

## Stop sharing

Stop the container and rerun the status check above. The running-container list should show no Honeygain row.

```bash
docker stop honeygain
docker ps --filter 'name=^/honeygain$'
```

If you are done with this setup, remove the stopped container to discard its saved configuration. Honeygain removes inactive devices from the dashboard after 14 days. [Honeygain Docker management](https://support.honeygain.com/hc/en-us/articles/30688479267868-How-to-run-Honeygain-on-Docker) · [Device removal policy](https://support.honeygain.com/hc/en-us/articles/30688346556956-How-many-devices-can-I-use-and-how-do-I-manage-them)

```bash
docker rm honeygain
```

[How to secure internet sharing applications](https://simeononsecurity.com/other/how-to-secure-internet-sharing-applications/)
