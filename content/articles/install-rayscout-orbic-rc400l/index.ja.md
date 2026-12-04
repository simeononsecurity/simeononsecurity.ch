---
title: "認証済みUSBアクセスでOrbic RC400LにRayScoutをインストールする"
date: 2026-12-03
lastmod: 2026-12-03
toc: true
draft: false
description: "RayScoutのデモを実行するか、USB経由の管理者アクセスが認証されたOrbic RC400Lにハブをインストールします。"
genre: ["無線セキュリティ", "プライバシー", "ネットワーク診断"]
tags: ["RayScout", "Orbic RC400L", "Rayhunter", "Android Debug Bridge", "インストール"]
cover: "/img/cover/install-rayscout-orbic-rc400l.webp"
coverAlt: "USBケーブルでノートパソコンにつながれた小型ホットスポットの編集用イラスト。"
coverCaption: ""
---

プロジェクトのARMv7ハブをOrbic RC400LにコピーしてRayScoutをインストールします。**既存のUSBデバッグセッションに管理者アクセス権があること**を確認してください。ハブをフォアグラウンドで起動し、USB転送経由でダッシュボードを開きます。標準状態のOrbicや、管理者アクセスが設定されていない端末では、下記のデスクトップデモから始めてください。模擬観測データを表示する同じインターフェースを利用できます。

このガイドは**v1.0.1**リリースに基づいています。デスクトップ実行ファイルは各OS向けのインストーラーです。別ファイルの`rayscout-linux-armv7`は、ここで使用するハブのバイナリです。インストーラーとタグ付きREADMEではメニュー項目が異なり、ネットワークインストーラーはデバイスへの特権アクセス経路に依存します。以下の直接コピー手順では既存のUSBセッションを使用します。タグ付きソースを基に手順を確認しました。実機での実行は未検証です。[RayScout v1.0.1リリース](https://github.com/anubisdarkwatch/RayScout/releases/tag/v1.0.1)

## 端末を確認してファイルをダウンロードする

1. ハードウェアラベルを読みます。EFF Rayhunterが動作する**Orbic RC400L**を使用してください。外見が似たRC400LXや、Rayhunter対応の別端末には、それぞれ互換性の確認が必要です。[RayScoutのハードウェア要件](https://github.com/anubisdarkwatch/RayScout/tree/v1.0.1#hardware-capabilities)
2. 必要なRayhunterの録画をエクスポートし、ホットスポットの外部に保存します。端末を充電し、データ転送対応のUSBケーブルでAndroid Debug Bridge（ADB）を使うコンピューターに接続します。[EFFの録画操作](https://efforg.github.io/rayhunter/using-rayhunter.html#the-web-ui) · [Android Debug Bridgeのドキュメント](https://developer.android.com/tools/adb)
3. タグ付きリリースから`rayscout-linux-armv7`と[同じタグの`rules.json`](https://raw.githubusercontent.com/anubisdarkwatch/RayScout/v1.0.1/rules.json)をダウンロードします。macOSでは`shasum -a 256 rayscout-linux-armv7`、Linuxでは`sha256sum rayscout-linux-armv7`、PowerShellでは`Get-FileHash rayscout-linux-armv7 -Algorithm SHA256`を実行してバイナリのSHA-256を計算します。[GitHub v1.0.1リリースのメタデータ](https://api.github.com/repos/anubisdarkwatch/RayScout/releases/tags/v1.0.1)にあるARMv7アセットの`digest`と完全な値を比較します。一致すれば、ダウンロードしたファイルが公開アセットと一致します。

## USB経由でハブを配置して起動する

コンピューターでUSBセッションを確認します。この手順ではOrbicだけを接続してください。ADBが想定した端末を`device`として表示し、既存のシェルが`uid=0`を返したら続行します。ADBが`unauthorized`を表示する場合や、シェルのユーザーIDが異なる場合は、ファイルをコピーする前に中止してください。[ADBの端末とシェルに関するドキュメント](https://developer.android.com/tools/adb)

```sh
adb devices -l
adb shell id
```

ダウンロードした2つのファイルがあるフォルダーで、次の内容を`config.json`として保存します。両方のリスナーは端末のループバックインターフェースにバインドされます。この例では専用のデータディレクトリを使い、ダッシュボードの確認中はGPS転送を無効にします。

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

新しいステージングディレクトリを作成します。この手順ではバイナリの別コピーを配置し、起動設定とファイアウォール設定は変更しません。[RayScoutの設定ソース](https://github.com/anubisdarkwatch/RayScout/blob/v1.0.1/orbic-hub/internal/config/config.go)

```sh
adb shell 'mkdir /data/rayscout-local && chmod 700 /data/rayscout-local && echo "Staging directory created"'
```

ADBが**Staging directory created**と出力した場合に限り続行します。次のコマンドを順番に実行し、転送または権限変更に失敗したら停止してください。

```sh
adb push rayscout-linux-armv7 /data/rayscout-local/rayscout
adb push rules.json /data/rayscout-local/rules.json
adb push config.json /data/rayscout-local/config.json
adb shell chmod 700 /data/rayscout-local/rayscout
adb shell
```

Orbicのシェルでハブをフォアグラウンド起動します。

```sh
/data/rayscout-local/rayscout -config /data/rayscout-local/config.json
```

そのターミナルは開いたままにします。2つ目のターミナルでコンピューターへのポート転送を設定します。`--no-rebind`により、ADBがコンピューター側の既存の転送を置き換えることはありません。[ADBコマンドリファレンス](https://android.googlesource.com/platform/packages/modules/adb/+/refs/heads/main/docs/user/adb.1.md)

```sh
adb forward --no-rebind tcp:8090 tcp:8090
```

転送が成功したら、接続中のコンピューターで **`http://127.0.0.1:8090`** を開きます。ADBが競合を報告した場合は中止して、既存の割り当てを確認してください。ダッシュボードが読み込まれ、Rayhunterの状態が表示されることを確認します。状態をホットスポットのWi-Fi経由で開いたRayhunterダッシュボードと比較してください。自分のアクセスポイントの新しい観測データで収集経路を確認できます。コレクターの更新を待ち、問題の診断にはフォアグラウンドログを使います。

作業が終わったら、RayScoutを実行しているターミナルで**Ctrl+C**を押します。上記で作成した転送があれば、`adb forward --remove tcp:8090`で削除します。ステージングしたファイルと保存済みセッションは`/data/rayscout-local`に残ります。この手順では再起動後にハブを手動で起動する必要があります。Wi-Fiアクセス用のインストールでは、既定で **`http://192.168.1.1:8090`** を使います。このUSB設定ではコンピューターに転送されたアドレスを使います。[RayScout起動ソース](https://github.com/anubisdarkwatch/RayScout/blob/v1.0.1/orbic-hub/cmd/rayscout/main.go) · [RayScoutダッシュボードのドキュメント](https://github.com/anubisdarkwatch/RayScout/tree/v1.0.1#accessing-the-dashboard-pc-vs-phone)

## Orbicなしでダッシュボードを試す

macOSまたはLinuxに対応するGoツールチェーンをインストールします。このモジュールの最低要件はGo 1.22です。v1.0.1のソースを新しいディレクトリにダウンロードして展開し、`orbic-hub`に移動してハブ実行ファイルをビルドします。デモのHTTP、GPS入力、セッションファイルをローカルに保つため、専用の設定を使います。[Goのインストール](https://go.dev/doc/install) · [RayScoutモジュール](https://github.com/anubisdarkwatch/RayScout/blob/v1.0.1/orbic-hub/go.mod)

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

**`http://127.0.0.1:8090`**を開き、模擬観測データが表示されるまで待ちます。Apple Silicon搭載Macでのデスクトップテストでは、デモダッシュボードとサンプル観測データを確認しました。タグ付きv1.0.1ソースは内部で`1.0.0`と報告するため、タグまたは公開されたダイジェストでダウンロードを識別してください。デモは**Ctrl+C**で停止します。[RayScoutデモの起動](https://github.com/anubisdarkwatch/RayScout/blob/v1.0.1/orbic-hub/cmd/rayscout/main.go)

## 適切なハードウェアから始める

STS Collectiveは[ファームウェアを選択できる準備済みOrbic端末](https://stscollective.com/discount/SIMEONONSECURITY?redirect=%2Fproducts%2Forbic-rc400l-rayhunter-firmware-condition)を提供しています。掲載内容にDagShellがある場合はRayScoutを探してください。ハブを自分でインストールする場合は、注文前にRC400Lのラベルと既存のUSB管理者アクセスを確認します。対象商品にはコード**SIMEONONSECURITY**で最大20%の割引が適用されます。

センサーやエクスポートを追加する前に、[RayScoutがRayhunterに追加する機能](/articles/rayscout-orbic-rc400l-rf-monitoring/)を読みます。[Orbicプライバシーラボガイド](/articles/orbic-rc400l-rayhunter-dagshell-rayscout-privacy-lab/)ですべての3サービスを確認するか、録画と端末の診断には[Rayhunterトラブルシューティングガイド](/articles/advanced-rayhunter-techniques-troubleshooting-2026/)を使います。
