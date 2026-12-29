---
title: "安全なスマートホームハブ"
date: 2023-09-16
lastmod: 2026-12-29
toc: true
draft: false
description: "インターネットが切れても照明は点灯しますか。5つの構成を比較し、家庭内ネットワークを動かしたままセンサーから照明までのルールを試します。"
genre: ["テクノロジー", "ホームセキュリティ", "スマートホーム", "ホームオートメーション", "プライバシー", "モノのインターネット", "デジタルセキュリティ", "接続デバイス", "住宅改善", "家電製品"]
tags: ["おすすめスマートホームハブ", "安全なホームオートメーション", "Amazonスマートデバイス", "プライバシー重視のコントローラー", "Z-WaveとZigbeeの比較", "安全なホーム接続", "スマートホームのプライバシー", "ホームオートメーションガイド", "安全なコントローラーの選び方", "コネクテッドライフのソリューション", "スマートホームハブ", "ホームオートメーションのセキュリティ", "Amazon", "安全なデバイス", "プライバシー", "スマート技術", "コネクテッドライフ", "ホームセキュリティ", "Z-Wave", "Zigbee"]
cover: "/img/cover/secure-smart-home-hubs.webp"
coverAlt: "プライバシーと操作性を守る安全なスマートホームハブ。"
coverCaption: "安全性と利便性を両立: Amazonの安全なスマートホームハブ"
---
## ホームオートメーションのセキュリティ: Amazonの安全なスマートホームハブとコントローラー

### はじめに

インターネットが切れても照明は点灯しますか。5つの構成を比較し、家庭内ネットワークを動かしたままセンサーから照明までのルールを試します。

## 安全なスマートホームオートメーションの必要性

センサー、操作、アプリ、通知ごとに、メーカーのサービスに依存するか確認します。

## 安全性を重視したスマートホームハブとコントローラー

写真と購入リンクは以前のものです。正確な型番やリビジョンはメーカーのリンクで確認してください。

### [Amazon Echo (第4世代) - 操作の中心](https://amzn.to/43RJndY)

対応する Zigbee 機器をペアリングします。 [Echo (4th Gen)](https://developer.amazon.com/en-US/blogs/alexa/device-makers/2023/05/alexa-matter-update-may-2023)

{{< figure src="alexa.webp" alt="Amazon Echo（第4世代）" link="https://amzn.to/43RJndY" >}}

#### 主な特徴:

- Echo は Matter 機器向けの Thread ボーダールーターになります。
- 音声履歴を見直し、Guard+ を使っていた場合は [Emergency Assist](https://www.amazon.com/gp/help/customer/display.html?nodeId=Teba2rFBrAfqIlHCOm) の提供状況を確認します。

### [Ring Alarm ベースステーション（第2世代）](https://ring.com/products/alarm-base-station-v2) {#ring-alarm-5点セット---自宅を守る}

第2世代のベースステーションにはサイレンが内蔵されています。 キットのキーパッドは別体です。 [Ring Alarm Base Station (2nd Gen)](https://ring.com/products/alarm-base-station-v2)

{{< figure src="ring.webp" alt="Ring Alarm 5点セット" link="https://ring.com/products/alarm-base-station-v2" >}}

#### 主な特徴:

- 対応する Z-Wave 機器と、携帯回線バックアップや監視の契約を確認し、2段階認証を有効にします。
- 対応する警報用機器。

### [Samsung SmartThings - 幅広い互換性](https://amzn.to/4576RN0)

[Aeotec Smart Home Hub 2](https://aeotec.com/products/smartthings-smart-home-hub-2/)

Aeotec Hub 2 は Zigbee、Matter、Thread に対応します。

{{< figure src="smartthings.webp" alt="Samsung SmartThingsホームハブ" link="https://amzn.to/4576RN0" >}}

#### 主な特徴:

- デバイスドライバーを確認し、ルール全体をローカルで試します。
- Zigbee、Matter、Thread。

### [Hubitat Home Automation Hub - 自分の家を自分のルールで](https://amzn.to/47aa14B)

[Hubitat Elevation C-8 Pro](https://hubitat.com/products/7194320273451)

C-8 Pro は Zigbee と Z-Wave に対応し、ルールをローカルで実行します。

{{< figure src="hubitat.webp" alt="Hubitatホームオートメーションハブ" link="https://amzn.to/47aa14B" >}}

#### 主な特徴:

- 地域に合う Z-Wave モデルを選び、外部サービスへの依存を確認します。
- Zigbee と地域に対応した Z-Wave。

### [Home Assistant - 自分専用のスマートホーム管理ツール](https://www.home-assistant.io/)

[**Home Assistant**](https://www.home-assistant.io/) は自宅で動作します。

{{< figure src="homeassistant.webp" alt="Home Assistantハブ" link="https://www.home-assistant.io/" >}}

#### 主な機能:

- ローカル統合を使用し、Green には別途 Zigbee コーディネーターを用意します。
- 完全な制御とカスタマイズができるオープンソースのプラットフォーム 多数のスマートデバイスやプロトコルとの連携

#### 構築に必要なもの

[Connect ZBT-2](https://www.home-assistant.io/connectivity/zigbee/) · [Raspberry Pi のインストール手順](https://www.home-assistant.io/installation/raspberrypi/)

以下の Raspberry Pi と USB の購入先は以前のものです。 型番、ファームウェア、販売地域を確認してください。

- [Raspberry Pi 4 8GB Starter Kit](https://amzn.to/3qijFl6)
- プロトコル別のアダプター
  - [GoControl HUSBZB-1](https://amzn.to/3OFEJvb). 旧型の複合アダプター (Zigbee + Z-Wave)
  - [SONOFF Zigbee 3.0 USB Dongle](https://amzn.to/44SWvAF). Zigbee 専用
  - [Aeotec Z-Stick 7](https://amzn.to/44PY7Ln). Z-Wave 専用

## 対象機種の比較

| 構成 | 確認する接続 | インターネット切断時 |
| --- | --- | --- |
| Echo (4th Gen) | Zigbee または Matter。Thread ボーダールーター。 | ルーチン、音声、アプリ、外部サービスを個別に試します。 |
| Ring Alarm Base Station (2nd Gen) | 対応する警報用機器。 | ローカル制御と契約による携帯回線バックアップを別々に確認します。 |
| Aeotec Smart Home Hub 2 | Zigbee、Matter、Thread。 | ドライバーとルール全体がローカルで動くか確認します。 |
| Hubitat Elevation C-8 Pro | Zigbee と地域に対応した Z-Wave。 | 遠隔通知など外部サービスに依存するか確認します。 |
| Home Assistant Green + Connect ZBT-2 | ZHA 経由の Zigbee センサーと照明。 | ローカルルールは動くはずです。クラウドと遠隔アクセスは別に確認します。 |

[オフラインで使える Home Assistant の機能](https://www.home-assistant.io/faq/works-without-internet/)

## ドアセンサーと照明をオフラインで試す

Green と Connect ZBT-2 に、ZHA 経由で Zigbee のドアセンサーと電球を登録します。警報、錠、重要サービスから独立した機器で試します。

1. ドアが開くと点灯するルールを作ります。 [オートメーションエディター](https://www.home-assistant.io/docs/automation/editor/) · **設定 > オートメーションとシーン** · **照明を点灯**
2. まずオンラインで試します。
3. 試験用ネットワークのインターネット接続だけを止め、ローカル画面には接続でき、公開サイトには接続できないことを確認します。
4. 消灯し、センサーを閉じた状態から再試験します。
5. 回線を復旧して繰り返し、機器、ファームウェア、3回の結果を記録します。

## セキュリティを強化するプロトコル

### Z-Wave {#z-wave---暗号化の要塞}

Z-Wave S2 は AES-128 を使用します。無線機器の地域をそろえ、登録後のセキュリティクラスと電池残量を確認します。

### Zigbee {#zigbee---安全なメッシュネットワーク}

Zigbee は AES-128 とルーターによるメッシュを使用します。登録後は新規参加を無効にし、設置場所で通信範囲を確認します。

## まとめ

使う機器とルールに合わせて構成を選びます。拡張前にローカルでの結果を確認してください。

______

## 参考資料

1. [Amazon Echo (4th Gen)](https://amzn.to/43RJndY)
2. [Ring ドア・窓用センサー6個セット](https://amzn.to/3OFKRU0)
3. [Samsung SmartThings](https://amzn.to/4576RN0)
4. [Hubitat Home Automation Hub](https://amzn.to/47aa14B)
5. [Z-Waveテクノロジー](https://z-wavealliance.org/z-wave-specifications/)
6. [Zigbee Alliance](https://csa-iot.org/all-solutions/zigbee/)
