---
title: "Rayhunter、DagShell、RayScoutを使うOrbic RC400Lプライバシーラボ"
date: 2026-12-03
lastmod: 2026-12-03
toc: true
draft: false
description: "Orbic RC400Lのプライバシーラボを構成し、Rayhunter、DagShell、RayScoutのローカルダッシュボードをテストします。"
genre: ["無線セキュリティ", "プライバシー", "ネットワーク診断"]
tags: ["Orbic RC400L", "Rayhunter", "DagShell", "RayScout", "プライバシーラボ"]
cover: "/img/cover/orbic-rc400l-rayhunter-dagshell-rayscout-privacy-lab.webp"
coverAlt: "3つの独立したダッシュボードパネルの中央に小型ホットスポットを配置した編集用イラスト。"
coverCaption: ""
---

Orbic RC400Lは、ポケットサイズのLTEホットスポットに3つの役割をまとめます。**EFF Rayhunter**は異常なセルラー信号を検出します。**DagShell**はホットスポットのインターフェース、ルート、接続状態を表示します。**RayScout**はWi-Fiと接続中の基地局の観測情報を加え、Rayhunterのアラートを要約します。プライベートなペネトレーションテスト環境では、3つの画面を使って自分の機器を記録し、どの層が結果を出したかを把握できます。

準備済みの端末、またはすでに許可を得たアクセスから始めます。サービスを一つずつ確認し、再起動後に動作したものを記録してください。RayScoutのメンテナーは、Rayhunterおよび任意のDagShellと同時に使う方法を説明しています。ここで説明する3ツール構成は、各プロジェクトのドキュメントとソースコードに照らして確認しました。1台での性能と安定性は、ハードウェア上でのテストが必要です。[RayScout v1.0.1のドキュメント](https://github.com/anubisdarkwatch/RayScout/tree/v1.0.1)

## 3つのツールと3つのローカルダッシュボード

Orbic専用のプライベートWi-Fiに接続し、スキームとポートを含む完全なアドレスを入力します。以下のアドレスは、ホットスポットのデフォルトゲートウェイと各サービスのデフォルト待受ポートを前提とします。

| ツール | ダッシュボード | 用途 |
| --- | --- | --- |
| EFF Rayhunter | `http://192.168.1.1:8080` | セルラー記録を開始または確認し、ヒューリスティックを調べ、キャプチャをダウンロードします。 |
| DagShell | `https://192.168.1.1:8443/` | 稼働時間、ホットスポットのインターフェース、ルート、アクティブな接続を確認します。 |
| RayScout | `http://192.168.1.1:8090` | Wi-Fiと基地局の観測情報、Rayhunterの状態を確認し、ローカルセッションをエクスポートします。 |

RayhunterとRayScoutはHTTPでダッシュボードを提供します。DagShellはローカル証明書を使ってHTTPSで接続します。ブラウザーの警告は、証明書への信頼が確立されていないことを示します。ダッシュボードを信頼する前に、プロビジョニング記録で証明書または署名した認証局を確認してください。管理インターフェースはプライベートな管理用リンク内に置いてください。[EFFのWeb UIドキュメント](https://efforg.github.io/rayhunter/using-rayhunter.html#the-web-ui) · [DagShellダッシュボードへのアクセス](https://github.com/dagnazty/DagShell#accessing) · [RayScoutダッシュボードへのアクセス](https://github.com/anubisdarkwatch/RayScout/tree/v1.0.1#accessing-the-dashboard-pc-vs-phone)

## サービスを一つずつ起動する

1. **Rayhunterから始めます。** ハードウェアラベルにRC400Lと記載されていることを確認します。セルラー監視には対応するSIMを挿入してください。EFFによると、Rayhunterに有料プランは不要です。ホットスポットで通常のインターネット通信を行う場合は、通信事業者の別要件が適用されます。Rayhunterを開き、妥当な時刻の記録があるか確認します。短い基準キャプチャを保存してください。[EFF Rayhunter FAQ](https://efforg.github.io/rayhunter/faq.html#do-i-need-an-active-sim-card-to-use-rayhunter) · [Verizon Orbicサポート](https://www.verizon.com/support/verizon-orbic-speed-mobile-hotspot/)
2. **準備済み、または管理下にある端末でDagShellを確認します。** HTTPSダッシュボードを開き、稼働時間を確認します。IPとルーティングの表示を、テスト環境の既知の構成と比べてください。導入記録でインストール済みビルドと証明書を確認します。確認作業は読み取り専用の診断に限ります。[DagShellプロジェクトのドキュメント](https://dagnazty.github.io/DagShell/) · [DagShellとRayhunterのガイド](/articles/dagshell-orbic-rcl400-custom-firmware-guide-2026/#相互補完する機能)
3. **既存の許可済みUSB管理アクセスを使ってRayScoutを追加します。** ARMv7ハブとUSB専用ダッシュボードには、[RayScoutインストールガイド](/articles/install-rayscout-orbic-rc400l/)を使います。この構成では、接続先コンピューターの`http://127.0.0.1:8090`で開きます。Wi-Fiにバインドされた標準のRayScoutサービスは表内のアドレスを使います。BluetoothセンサーやGPSソースを追加する前に、[RayScoutの概要](/articles/rayscout-orbic-rc400l-rf-monitoring/)を読んでください。
4. **再起動して確認を繰り返します。** 標準の管理ページ、Rayhunterの記録、DagShellの状態を確認します。USB専用ガイドを使った場合は、RayScoutを手動で再起動してください。ダッシュボードに接続できればWebサービスの応答は確認できます。記録の時刻が新しくなったこと、ネットワーク状態が更新されたこと、新たな観測があることを確認し、3つのデータ経路を検証します。

**インストール範囲を明確にします。** 各プロジェクトが文書化している手順は、特権を伴うOrbicアクセス経路を使います。RayhunterとDagShellを設定済みの端末は、最初の2つのダッシュボードを確認する基準になります。RayScoutのUSB手順は、管理用USBアクセスがすでにあることを前提とします。端末にそのアクセスがない場合は、シミュレーションデモから始めてください。

## 軽い負荷でサービスを確認する

自分のアクセスポイントと既知のネットワーク構成を使います。RayScoutで、そのアクセスポイントの新しい観測を探します。DagShellではホットスポットのルートと状態を確認します。Rayhunterでは、現在の記録時刻と名前付きヒューリスティック警告を記録します。テスト中に設定を変えず、既知の構成と結果を比較してください。

**ポートを分けても無線機能は分離されません。** RayScoutはモデムのATインターフェースをポーリングし、RayhunterのローカルHTTPインターフェースからデータを読みます。一部のモデムインターフェースはDagShellと重複します。結果が止まったり一貫しなくなったりしたら、追加のモデムポーリングを止め、Rayhunter単体でもう一度確認します。変更のたびに比較し、バージョンと症状を記録してください。[RayScoutセルラーコレクター](https://github.com/anubisdarkwatch/RayScout/blob/v1.0.1/orbic-hub/internal/collectors/cell.go) · [DagShell端末設定](https://github.com/dagnazty/DagShell/blob/main/orbic_fw_c/device_config.h)

3つすべてのダッシュボードに接続できない場合は、`http://192.168.1.1`でOrbic標準管理ページを開き、Wi-Fi接続とゲートウェイを確認してください。1つだけに接続できない場合はスキームとポートを確認し、そのサービスが動作中か調べます。[Verizonの標準管理手順](https://www.verizon.com/support/knowledge-base-232789/)

ホットスポットの識別には[Rayhunter端末互換性FAQ](/articles/how-to-flash-rayhunter-devices-complete-guide/#デバイスと互換性に関する質問)、記録の問題には[Rayhunterトラブルシューティングガイド](/articles/advanced-rayhunter-techniques-troubleshooting-2026/)、結果の解釈には[Rayhunterセキュリティ分析ガイド](/articles/rayhunter-security-analysis-best-practices-2026/)を使います。アラートは調査の手掛かりです。何も検出されない結果でも監視がないとは断定できません。[初期導入時にEFFが報告した結果](https://www.eff.org/deeplinks/2025/09/rayhunter-what-we-have-found-so-far)

## 必要なら準備済みの基準機を注文する

STS CollectiveではOrbicの関連製品を3種類注文できます。DagShellの選択肢がある場合はRayScoutを選び、注文前にファームウェア、ハードウェアラベル、付属品を確認してください。対象商品は**SIMEONONSECURITY**で最大20%割引になります。

- [RayhunterとDagShellを準備したOrbic RC400L](https://stscollective.com/discount/SIMEONONSECURITY?redirect=%2Fproducts%2Forbic-rcl400-rayhunter-dagshell-hotspot)
- [状態とファームウェアを選べるOrbic](https://stscollective.com/discount/SIMEONONSECURITY?redirect=%2Fproducts%2Forbic-rc400l-rayhunter-firmware-condition)
- [ファームウェアを選べる開封済みOrbic RC400L](https://stscollective.com/discount/SIMEONONSECURITY?redirect=%2Fproducts%2Frayhunter-cell-site-simulator-imsi-catcher-stingray-detector-orbic-rc400l)

最初に答えたい疑問を基準に構成を作ります。セルラー信号にはRayhunter、ホットスポットの設定確認にはDagShell、周辺の無線ネットワーク観測にはRayScoutを使います。記録と位置情報は、内容を確認するまでローカルに保存してください。
