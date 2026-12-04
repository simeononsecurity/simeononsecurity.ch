---
title: "Установка RayScout на Orbic RC400L с разрешённым доступом по USB"
date: 2026-12-03
lastmod: 2026-12-03
toc: true
draft: false
description: "Запустите демоверсию RayScout или установите хаб на Orbic RC400L с разрешённым административным доступом по USB."
genre: ["Безопасность беспроводных сетей", "Конфиденциальность", "Диагностика сети"]
tags: ["RayScout", "Orbic RC400L", "Rayhunter", "Android Debug Bridge", "установка"]
cover: "/img/cover/install-rayscout-orbic-rc400l.webp"
coverAlt: "Редакционная иллюстрация компактной точки доступа, подключённой к ноутбуку через USB."
coverCaption: ""
---

Установите RayScout, скопировав ARMv7-хаб проекта на Orbic RC400L, **существующий сеанс отладки по USB которого уже имеет права администратора**. Запустите хаб в переднем плане и откройте панель через переадресацию USB. На стандартном Orbic или устройстве без уже настроенного доступа администратора начните с настольной демоверсии ниже. В ней будет тот же интерфейс с имитированными наблюдениями.

В этом руководстве рассматривается выпуск **v1.0.1**. Настольные исполняемые файлы являются установщиками для соответствующих операционных систем. Отдельный файл `rayscout-linux-armv7` — это используемый здесь исполняемый файл хаба. Пункты меню установщика и README с тегом различаются, а сетевой установщик использует привилегированный способ доступа к устройству. Прямая процедура копирования ниже использует существующий сеанс USB. Её проверили по исходному коду с тегом. Запуск на устройстве ещё не проверен. [Выпуск RayScout v1.0.1](https://github.com/anubisdarkwatch/RayScout/releases/tag/v1.0.1)

## Проверьте устройство и скачайте файлы

1. Прочитайте маркировку оборудования. Используйте **Orbic RC400L** с работающим EFF Rayhunter. Для похожего на него RC400LX или другого устройства с поддержкой Rayhunter нужны отдельные подтверждения совместимости. [Требования RayScout к оборудованию](https://github.com/anubisdarkwatch/RayScout/tree/v1.0.1#hardware-capabilities)
2. Экспортируйте нужные записи Rayhunter и сохраните их вне точки доступа. Зарядите устройство и подключите его кабелем USB с поддержкой передачи данных к компьютеру с Android Debug Bridge (ADB). [Управление записями EFF](https://efforg.github.io/rayhunter/using-rayhunter.html#the-web-ui) · [Документация Android Debug Bridge](https://developer.android.com/tools/adb)
3. Скачайте `rayscout-linux-armv7` из выпуска с тегом и [`rules.json` из того же тега](https://raw.githubusercontent.com/anubisdarkwatch/RayScout/v1.0.1/rules.json). Вычислите SHA-256 исполняемого файла командой `shasum -a 256 rayscout-linux-armv7` в macOS, `sha256sum rayscout-linux-armv7` в Linux или `Get-FileHash rayscout-linux-armv7 -Algorithm SHA256` в PowerShell. Сравните полное значение с `digest` для ресурса ARMv7 в [метаданных выпуска GitHub v1.0.1](https://api.github.com/repos/anubisdarkwatch/RayScout/releases/tags/v1.0.1). Совпадение подтверждает, что скачанный файл соответствует опубликованному ресурсу.

## Передайте и запустите хаб через USB

На компьютере проверьте сеанс USB. Для этой процедуры подключите только Orbic. Продолжайте, когда ADB показывает нужное устройство со статусом `device`, а существующая оболочка сообщает `uid=0`. Если ADB сообщает `unauthorized` или оболочка возвращает другой идентификатор пользователя, остановитесь до копирования файлов. [Документация ADB об устройствах и оболочке](https://developer.android.com/tools/adb)

```sh
adb devices -l
adb shell id
```

В папке с двумя скачанными файлами сохраните следующий текст как `config.json`. Оба прослушивающих адреса привязаны к интерфейсу loopback устройства. В примере используется отдельный каталог данных, а переадресация GPS отключена на время проверки панели.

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

Создайте новый каталог для размещения файлов. Эти действия устанавливают отдельную копию исполняемого файла и не затрагивают настройки запуска и брандмауэра. [Исходный код конфигурации RayScout](https://github.com/anubisdarkwatch/RayScout/blob/v1.0.1/orbic-hub/internal/config/config.go)

```sh
adb shell 'mkdir /data/rayscout-local && chmod 700 /data/rayscout-local && echo "Staging directory created"'
```

Продолжайте, только если ADB выводит **Staging directory created**. Выполняйте команды ниже по порядку и остановитесь, если передача файла или изменение прав завершится ошибкой.

```sh
adb push rayscout-linux-armv7 /data/rayscout-local/rayscout
adb push rules.json /data/rayscout-local/rules.json
adb push config.json /data/rayscout-local/config.json
adb shell chmod 700 /data/rayscout-local/rayscout
adb shell
```

В оболочке Orbic запустите хаб в переднем плане.

```sh
/data/rayscout-local/rayscout -config /data/rayscout-local/config.json
```

Оставьте этот терминал открытым. Во втором терминале настройте переадресацию на компьютер. Параметр `--no-rebind` не позволяет ADB заменить существующую переадресацию порта компьютера. [Справочник по командам ADB](https://android.googlesource.com/platform/packages/modules/adb/+/refs/heads/main/docs/user/adb.1.md)

```sh
adb forward --no-rebind tcp:8090 tcp:8090
```

После успешной переадресации откройте **`http://127.0.0.1:8090`** на подключённом компьютере. Если ADB сообщает о конфликте, остановитесь и проверьте существующее соответствие портов. Убедитесь, что панель загружается и показывает статус Rayhunter. Сравните его со статусом в панели Rayhunter через Wi-Fi точки доступа. Новое наблюдение собственной точки доступа проверяет сбор данных. Дождитесь обновления сборщиков и используйте журнал переднего плана для диагностики.

По завершении нажмите **Ctrl+C** в терминале с работающим RayScout. Если вы создали описанную выше переадресацию, удалите её командой `adb forward --remove tcp:8090`. Файлы и возможный сохранённый сеанс останутся в `/data/rayscout-local`. При таком способе после перезагрузки хаб нужно запускать вручную. В установке с доступом по Wi-Fi по умолчанию используется **`http://192.168.1.1:8090`**. Эта USB-конфигурация использует адрес компьютера, указанный при переадресации. [Исходный код запуска RayScout](https://github.com/anubisdarkwatch/RayScout/blob/v1.0.1/orbic-hub/cmd/rayscout/main.go) · [Документация панели RayScout](https://github.com/anubisdarkwatch/RayScout/tree/v1.0.1#accessing-the-dashboard-pc-vs-phone)

## Проверьте панель без Orbic

В macOS или Linux установите поддерживаемую цепочку инструментов Go. Минимальная версия Go для модуля — 1.22. Скачайте и распакуйте исходный код v1.0.1 в новую папку, перейдите в `orbic-hub` и соберите исполняемый файл хаба. Используйте отдельную конфигурацию, чтобы демонстрация сохраняла HTTP, вход GPS и файлы сеансов локально. [Установка Go](https://go.dev/doc/install) · [Модуль RayScout](https://github.com/anubisdarkwatch/RayScout/blob/v1.0.1/orbic-hub/go.mod)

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

Откройте **`http://127.0.0.1:8090`** и дождитесь имитированных наблюдений. Настольная проверка на Mac с Apple Silicon подтвердила работу панели и примеров наблюдений. Исходный код с тегом v1.0.1 сообщает внутреннюю версию `1.0.0`, поэтому определяйте скачанный файл по тегу или опубликованной контрольной сумме. Остановите демонстрацию клавишами **Ctrl+C**. [Запуск демоверсии RayScout](https://github.com/anubisdarkwatch/RayScout/blob/v1.0.1/orbic-hub/cmd/rayscout/main.go)

## Начните с подходящего устройства

STS Collective предлагает [подготовленные устройства Orbic с выбором прошивки](https://stscollective.com/discount/SIMEONONSECURITY?redirect=%2Fproducts%2Forbic-rc400l-rayhunter-firmware-condition). Ищите RayScout в предложениях, где указан DagShell. Если вы планируете установить хаб самостоятельно, перед заказом проверьте маркировку RC400L и наличие доступа администратора по USB. Используйте **SIMEONONSECURITY** для скидки до 20% на подходящие товары.

Прочитайте, [что RayScout добавляет к Rayhunter](/articles/rayscout-orbic-rc400l-rf-monitoring/), прежде чем добавлять датчики или экспортировать данные. Используйте [руководство лаборатории конфиденциальности Orbic](/articles/orbic-rc400l-rayhunter-dagshell-rayscout-privacy-lab/), чтобы проверить все три службы, или [руководство по устранению неполадок Rayhunter](/articles/advanced-rayhunter-techniques-troubleshooting-2026/) для диагностики записей и устройства.
