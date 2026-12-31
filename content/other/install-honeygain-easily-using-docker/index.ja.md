---
title: "Docker で Honeygain を実行する方法"
draft: false
toc: true
date: 2023-06-01
lastmod: 2026-12-31
description: "Docker で Honeygain を実行し、端末数の上限と登録を確認します。必要に応じて共有を停止する手順も紹介します。"
tags: ["Honeygain", "Docker", "インターネット接続の共有", "家庭用回線の IP アドレス", "帯域幅"]
cover: "/img/cover/An_animated_illustration_depicting_a_person_connecting_their_internet.webp"
coverAlt: "インターネット用のルーターを紙幣の束につなぐ人のイラスト。"
coverCaption: ""
---

Honeygain は、あなたのインターネット接続を顧客と共有し、対象となる通信量に応じてアカウントに報酬を加算します。報酬は地域の需要によって変わります。公式 Docker イメージでコンテナを 1 つ起動し、Honeygain に端末が登録されたことを確認します。共有は必要なときに停止できます。 [Honeygain の報酬が変動する理由](https://support.honeygain.com/hc/en-us/articles/30688325839644-Why-do-my-earnings-change)

{{< section-alias "install-honey-gainインターネットを共有することで受動的な収入を得る" "raspberry-pi用代替説明書" >}}

## 対応環境と端末数の上限

Honeygain の公式イメージは Linux コンテナで動作します。`latest` タグには `linux/amd64`、`linux/386`、`linux/arm64`、`linux/arm/v7` が掲載されています。イメージを取得する前に、Docker ホストのアーキテクチャを確認してください。Windows または macOS では、Docker Desktop を Linux コンテナモードで使用します。Raspberry Pi では、ボードとインストール済みの OS の両方のアーキテクチャを確認してください。 [公式イメージ](https://hub.docker.com/r/honeygain/honeygain) · [公開されているイメージタグ](https://hub.docker.com/r/honeygain/honeygain/tags)

Honeygain で共有できるのは、**グローバル IP アドレスごとに稼働中の端末 1 台**、かつ**1 アカウントにつき同時に最大 10 台**です。同じ回線を使うコンテナとアプリには、共通の上限が適用されます。Honeygain は共有の許可を得た回線でのみ実行してください。 [Honeygain の端末数制限](https://support.honeygain.com/hc/en-us/articles/30688346556956-How-many-devices-can-I-use-and-how-do-I-manage-them)

{{< section-alias "ハニーゲインアカウントを作成する" >}}

## Honeygain アカウントを作成する

アカウントを持っていない場合は作成してください。コンテナにはアカウントのメールアドレスと Honeygain のパスワードが必要です。Google または Facebook で登録した場合は、Honeygain のパスワード再設定手続きを使って先にパスワードを設定してください。 [当サイトの紹介リンクから登録](https://r.honeygain.me/HONEY9149D) · [Honeygain のパスワード再設定手順](https://support.honeygain.com/hc/en-us/articles/30688479726876-Can-t-log-in-Reset-your-password-or-use-social-login)

## Docker をインストールする

Linux には Docker Engine を、対応する Windows または macOS ホストには Docker Desktop をインストールします。イメージを取得し、利用規約に同意する前に内容を確認してください。 [Docker のインストール手順](https://docs.docker.com/get-started/get-docker/) · [Docker での Honeygain の設定方法](https://support.honeygain.com/hc/en-us/articles/30688479267868-How-to-run-Honeygain-on-Docker)

```bash
docker pull honeygain/honeygain
docker run --rm honeygain/honeygain -tou-get
```

{{< section-alias "docker-containerをインストールします" "dockerのインストール" "ビデオチュートリアル" >}}

## コンテナを起動する

利用規約に同意する場合は、次のコードブロックを Bash で実行します。`ACCOUNT_EMAIL` を自分のメールアドレスに、`DEVICE_NAME` を同じアカウントでまだ使っていない端末名に置き換えてください。入力内容が表示されないプロンプトで Honeygain のパスワードを入力します。この例ではバックグラウンドで実行し、自動再起動は行いません。

```bash
(
  IFS= read -r -s -p 'Honeygain: ' HG_PASSWORD || exit 1
  printf '\n'
  docker run --detach --name honeygain honeygain/honeygain \
    -tou-accept -email 'ACCOUNT_EMAIL' -pass "$HG_PASSWORD" -device 'DEVICE_NAME'
)
```

非表示入力を使うため、手入力するコマンドにパスワードの文字列は含まれません。ただし、Docker はアプリケーションの引数をコンテナの設定に保存します。Docker でこのコンテナを検査できる権限があれば、その引数を読み取れます。Honeygain 専用のパスワードと信頼できる Docker ホストを使ってください。認証情報や機密情報を伏せていない設定の確認結果を、スクリプト、スクリーンショット、サポートへの問い合わせに含めないでください。 [Docker の設定確認に関するドキュメント](https://docs.docker.com/engine/cli/formatting/)

## 端末の登録を確認する

```bash
docker ps --filter 'name=^/honeygain$'
```

状態が `Up`（稼働中）と表示されることを確認します。Honeygain のダッシュボードにサインインし、端末一覧で `DEVICE_NAME` に指定した名前と完全に一致する端末名を探します。Docker コンテナの稼働だけでは、端末が登録されたかどうかは確認できません。端末が表示されない場合は、ローカルでコンテナログを確認し、サインインやネットワークのエラーを探します。Honeygain に `Network overused`（ネットワークの利用上限超過）と表示されたら、同じグローバル IP アドレスで共有中の別の Honeygain 端末を停止してから、再度試してください。 [Honeygain のダッシュボード](https://dashboard.honeygain.com/) · [ネットワークの利用上限エラーへの対処](https://support.honeygain.com/hc/en-us/articles/30688404694428-Error-Network-overused)

```bash
docker logs --tail 50 honeygain
```

{{< section-alias "結論" >}}

## 共有を停止する

コンテナを停止し、先ほどの状態確認をもう一度実行します。稼働中のコンテナ一覧から Honeygain の行が消えているはずです。

```bash
docker stop honeygain
docker ps --filter 'name=^/honeygain$'
```

この構成を今後使わない場合は、停止したコンテナを削除して保存済みの設定を破棄します。Honeygain は端末が非アクティブになってから 14 日後に、その端末をダッシュボードから削除します。 [Docker での Honeygain の管理方法](https://support.honeygain.com/hc/en-us/articles/30688479267868-How-to-run-Honeygain-on-Docker) · [端末の削除ポリシー](https://support.honeygain.com/hc/en-us/articles/30688346556956-How-many-devices-can-I-use-and-how-do-I-manage-them)

```bash
docker rm honeygain
```

[インターネット接続を共有するアプリを安全に使う方法](https://simeononsecurity.com/other/how-to-secure-internet-sharing-applications/)
