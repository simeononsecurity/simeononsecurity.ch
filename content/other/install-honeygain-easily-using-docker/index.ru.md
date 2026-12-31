---
title: "Как запустить Honeygain в Docker"
draft: false
toc: true
date: 2023-06-01
lastmod: 2026-12-31
description: "Запустите Honeygain в Docker. Проверьте лимиты и регистрацию устройств, затем остановите передачу трафика."
tags: ["Honeygain", "Docker", "общий доступ к интернету", "IP домашнего подключения", "пропускная способность"]
cover: "/img/cover/An_animated_illustration_depicting_a_person_connecting_their_internet.webp"
coverAlt: "Иллюстрация человека, подключающего интернет-маршрутизатор к стопке денег."
coverCaption: ""
---

Honeygain предоставляет своим клиентам доступ к вашему интернет-соединению и начисляет вознаграждение на ваш аккаунт за подходящий трафик. Доход зависит от спроса в вашем регионе. Используйте официальный образ Docker, чтобы запустить один контейнер, проверить регистрацию устройства и при необходимости прекратить передачу трафика. [Почему меняется доход в Honeygain](https://support.honeygain.com/hc/en-us/articles/30688325839644-Why-do-my-earnings-change)

{{< section-alias "установить-honey-gain-получайте-пассивный-доход-делясь-своим-интернетом" "альтернативные-инструкции-для-raspberry-pi" >}}

## Поддерживаемые платформы и лимиты устройств

Официальный образ Honeygain запускается как контейнер Linux. Для тега `latest` указаны архитектуры `linux/amd64`, `linux/386`, `linux/arm64` и `linux/arm/v7`. Перед загрузкой образа проверьте архитектуру хоста Docker. В Windows или macOS используйте Docker Desktop с контейнерами Linux. На Raspberry Pi проверьте как модель платы, так и архитектуру установленной операционной системы. [Официальный образ](https://hub.docker.com/r/honeygain/honeygain) · [Опубликованные теги образа](https://hub.docker.com/r/honeygain/honeygain/tags)

Honeygain разрешает **одному устройству передавать трафик с каждого публичного IP-адреса** и **до 10 устройств, передающих трафик одновременно, на один аккаунт**. На контейнеры и приложения, использующие одно подключение, распространяется один и тот же лимит. Запускайте Honeygain только на подключении, которым вам разрешено делиться. [Лимиты устройств Honeygain](https://support.honeygain.com/hc/en-us/articles/30688346556956-How-many-devices-can-I-use-and-how-do-I-manage-them)

{{< section-alias "создайте-учетную-запись-honey-gain" >}}

## Создайте аккаунт Honeygain

При необходимости создайте аккаунт. Контейнеру нужны адрес электронной почты аккаунта и пароль Honeygain. Если вы зарегистрировались через Google или Facebook, сначала задайте пароль через процедуру сброса пароля Honeygain. [Зарегистрироваться по нашей реферальной ссылке](https://r.honeygain.me/HONEY9149D) · [Инструкция по сбросу пароля Honeygain](https://support.honeygain.com/hc/en-us/articles/30688479726876-Can-t-log-in-Reset-your-password-or-use-social-login)

## Установите Docker

Установите Docker Engine в Linux или Docker Desktop на поддерживаемую версию Windows или macOS. Загрузите образ и прочитайте условия использования до их принятия. [Инструкция по установке Docker](https://docs.docker.com/get-started/get-docker/) · [Настройка Honeygain в Docker](https://support.honeygain.com/hc/en-us/articles/30688479267868-How-to-run-Honeygain-on-Docker)

```bash
docker pull honeygain/honeygain
docker run --rm honeygain/honeygain -tou-get
```

{{< section-alias "установите-контейнер-docker" "видеоурок" >}}

## Запустите контейнер

Если вы согласны с условиями, выполните блок команд ниже в Bash. Замените `ACCOUNT_EMAIL` своим адресом электронной почты, а `DEVICE_NAME` именем, уникальным среди устройств вашего аккаунта. Введите пароль Honeygain по запросу. Bash не покажет вводимые символы. Контейнер будет работать в фоновом режиме без автоматического перезапуска.

```bash
(
  IFS= read -r -s -p 'Honeygain: ' HG_PASSWORD || exit 1
  printf '\n'
  docker run --detach --name honeygain honeygain/honeygain \
    -tou-accept -email 'ACCOUNT_EMAIL' -pass "$HG_PASSWORD" -device 'DEVICE_NAME'
)
```

Скрытый ввод позволяет не указывать сам пароль в тексте команды. Docker всё равно сохраняет аргументы приложения в конфигурации контейнера. Тот, у кого есть доступ к просмотру конфигурации этого контейнера через Docker, имеет доступ к этим аргументам. Используйте отдельный пароль для Honeygain и доверенный хост Docker. Не включайте учётные данные или необработанные результаты инспекции в скрипты, снимки экрана и обращения в службу поддержки. [Документация Docker по просмотру конфигурации контейнера](https://docs.docker.com/engine/cli/formatting/)

## Подтвердите регистрацию устройства

```bash
docker ps --filter 'name=^/honeygain$'
```

Проверьте, что состояние контейнера отображается как `Up` (запущен). Войдите в панель Honeygain и найдите в списке устройств имя, которое вы указали для `DEVICE_NAME`. Работающий контейнер Docker сам по себе не подтверждает регистрацию. Если устройства нет в списке, локально проверьте журналы контейнера на ошибки входа или сети. Если Honeygain сообщает `Network overused` (сеть уже используется), остановите другое устройство Honeygain на том же публичном IP-адресе и повторите попытку. [Панель Honeygain](https://dashboard.honeygain.com/) · [Как устранить ошибку занятой сети](https://support.honeygain.com/hc/en-us/articles/30688404694428-Error-Network-overused)

```bash
docker logs --tail 50 honeygain
```

{{< section-alias "заключение" >}}

## Прекратите передачу трафика

Остановите контейнер и повторите описанную выше проверку состояния. В списке работающих контейнеров не должно остаться строки Honeygain.

```bash
docker stop honeygain
docker ps --filter 'name=^/honeygain$'
```

Если эта установка вам больше не нужна, удалите остановленный контейнер вместе с его сохранённой конфигурацией. Honeygain удаляет неактивные устройства из панели через 14 дней. [Управление Honeygain в Docker](https://support.honeygain.com/hc/en-us/articles/30688479267868-How-to-run-Honeygain-on-Docker) · [Правила удаления устройств](https://support.honeygain.com/hc/en-us/articles/30688346556956-How-many-devices-can-I-use-and-how-do-I-manage-them)

```bash
docker rm honeygain
```

[Как защитить приложения для общего доступа к интернету](https://simeononsecurity.com/other/how-to-secure-internet-sharing-applications/)
