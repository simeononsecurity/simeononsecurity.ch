---
title: "Orbic RC400L上のRayScout：Wi-Fiと携帯網の監視"
date: 2026-12-03
lastmod: 2026-12-03
toc: true
draft: false
description: "RayScoutがOrbic RC400LのWi-Fi・携帯網の観測とEFF Rayhunterのアラートをどうまとめるかを説明します。"
genre: ["ワイヤレスセキュリティ", "プライバシー", "ネットワーク診断"]
tags: ["RayScout", "Orbic RC400L", "Rayhunter", "Wi-Fi監視", "携帯網のセキュリティ"]
cover: "/img/cover/rayscout-orbic-rc400l-rf-monitoring.webp"
coverAlt: "小型ホットスポットと、Wi-Fiおよび携帯網の信号を別々に示す編集用イラスト。"
coverCaption: ""
---
RayScoutはOrbic RC400Lを、Wi-Fiと携帯網の観測を確認するローカルダッシュボードにします。AnubisDarkwatchが開発する独立したGoプロジェクトで、EFF Rayhunterと並行して動き、選択したRayhunterアラートを取り込みます。主な利点は状況を一か所で把握できることです。近くの無線環境とRayhunterの検出結果を確認した後、Rayhunterを開いて元の携帯網記録を調べられます。[RayScoutプロジェクト](https://github.com/anubisdarkwatch/RayScout)

携帯網の監視だけを調べる場合は、まずRayhunterを使ってください。Wi-Fiの観測、位置情報付きのエクスポート、または任意のBluetoothセンサーが具体的な疑問への回答に役立つ場合は、RayScoutを追加します。この記事は2026年12月2日に公開されたRayScout 1.0.1を扱います。機能の説明は、タグ付けされたソースとプロジェクト文書に基づきます。[RayScout 1.0.1](https://github.com/anubisdarkwatch/RayScout/releases/tag/v1.0.1)

## RayScoutで確認できる情報

| 入力 | 標準のRC400L | 確認できる情報 |
| --- | --- | --- |
| Wi-Fi | 対応 | 2.4 GHzと5 GHzのアクセスポイントを観測し、MACアドレスのプレフィックスからベンダー情報を推定します。 |
| 携帯網 | 対応 | モデムからセル情報を取得し、Rayhunterアラートを別に要約します。 |
| Bluetooth Low Energy | センサーを追加 | 文書化されたXIAO ESP32-S3連携機器がBluetoothの観測情報をハブへ送ります。 |
| GPS | 位置情報源を追加 | 電話または互換機器が位置を提供し、地理情報を記録します。 |
| LoRa | 対応ハードウェアを追加 | オプションのWio-SX1262リレーが無線でアラートを送信します。 |

RayScoutはホットスポットのWi-Fiスキャン機能を使い、モデムに定期的に問い合わせてセル情報を取得します。Wi-Fiスキャンは通常のプローブ通信を送る場合があります。LoRaリレーをアラートに使うと無線送信が行われます。RC400LはLTEホットスポットです。RayScoutが新しい携帯網フィールドを解析できても、Orbicに5G無線機能が追加されるわけではありません。[RayScoutのバージョン文書](https://github.com/anubisdarkwatch/RayScout/tree/v1.0.1) · [Orbic Speed 4Gのマニュアル](https://orbic.us/cdn/shop/files/OrbicSpeed4G_UserGuide_2022_v2.pdf?v=3049508432229426286)

## Rayhunterをインストールしたままにする理由

 **Rayhunterはホットスポット自身の携帯網シグナリングを分析し** 、基地局シミュレーターに関係するパターンを探します。 **RayScoutはRayhunterの一部の検出結果を要約し** 、自分の観測と並べて表示します。ヒューリスティック名、時刻、またはキャプチャが必要な場合は、Rayhunterで元の記録を開いてください。RayScoutのセル変更とRayhunterの警告は別々の証拠です。どちらも近くの送信機を誰が運用しているかは特定しません。[EFFによるRayhunterの紹介](https://www.eff.org/deeplinks/2025/03/meet-rayhunter-new-open-source-tool-eff-detect-cellular-spying) · [初期導入時にEFFが確認した内容](https://www.eff.org/deeplinks/2025/09/rayhunter-what-we-have-found-so-far)

meshノードを追加した後、自分のアクセスポイントが2つ目の無線アドレスで表示されたとします。RayScoutを使えば観測結果を比較できます。その項目を不審と判断する前に、ルーターの無線機器一覧を確認してください。同じ時刻にRayhunterが携帯網イベントを警告した場合は、別々に調査して記録します。時刻が一致するだけでは、2つの事象を関連付ける根拠になりません。

## ダッシュボードを確認し、エクスポートを扱う

OrbicのプライベートWi-Fiに接続し、RayScoutには **`http://192.168.1.1:8090`** 、Rayhunterには **`http://192.168.1.1:8080`** を開きます。どちらもHTTPを使います。ホットスポットのWi-Fiをアクセス境界として扱い、共有ネットワークや公衆ネットワークに各インターフェースを公開しないでください。RayScoutサーバーでは観測情報に加えて設定とエクスポート操作も利用できます。[RayScoutダッシュボードの文書](https://github.com/anubisdarkwatch/RayScout/tree/v1.0.1#accessing-the-dashboard-pc-vs-phone) · [Rayhunter Web UIガイド](https://efforg.github.io/rayhunter/using-rayhunter.html#the-web-ui)

RayScoutは **WiGLE CSV、GeoJSON、KML** にエクスポートでき、任意で第三者へアップロードできます。まずローカルにエクスポートしてください。共有前に座標と無線識別子を確認します。自分の機器の周辺で取得した記録にも、近隣のネットワークが含まれたり、観測結果が自宅や移動経路と結び付いたりする可能性があります。[RayScoutのバージョン文書](https://github.com/anubisdarkwatch/RayScout/tree/v1.0.1)

 **ローカルのみで作業する場合** は、アップロード用の認証情報を設定せず、 **Live Map & Radar（ライブマップとレーダー）** を開く前にインターネットアクセスを遮断してください。タブは標準でStreet Map（道路地図）を開き、位置情報がある場合は外部の地図タイルを要求します。RSSIレーダー表示はオフラインで動作します。[RayScoutのマップとレーダーのソース](https://github.com/anubisdarkwatch/RayScout/blob/v1.0.1/orbic-hub/internal/server/web/index.html)

## 次の手順を選ぶ

シミュレーション用ダッシュボードを動かす場合や、管理済みのRC400Lにハブを追加する場合は、[RayScoutセットアップガイド](/articles/install-rayscout-orbic-rc400l/)から始めてください。[3つのダッシュボードを使うOrbicプライバシーラボ](/articles/orbic-rc400l-rayhunter-dagshell-rayscout-privacy-lab/)では、DagShellの役割と各サービスを確認する順序を説明しています。[Rayhunter対応デバイスの比較](/articles/rayhunter-device-comparison-2026-complete-review/)ではハードウェアを比較します。[Rayhunterセキュリティ分析ガイド](/articles/rayhunter-security-analysis-best-practices-2026/)では記録の確認方法を扱います。

 **ストアに関する案内。**  セットアップ済みのOrbicを購入する場合は、[ファームウェアを選択できるSTS Collectiveの商品ページ](https://stscollective.com/discount/SIMEONONSECURITY?redirect=%2Fproducts%2Forbic-rc400l-rayhunter-firmware-condition)を確認してください。DagShellオプション付きの商品でRayScoutを探し、注文前にファームウェアを確認します。対象商品は **SIMEONONSECURITY** で最大20%割引になります。
