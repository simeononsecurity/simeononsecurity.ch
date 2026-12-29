---
title: "効率的で安全なDockerコンテナの構築：初心者のためのガイド"
date: 2023-02-24
lastmod: 2026-12-29
toc: true
draft: false
description: "Docker で nginx コンテナを作成してテストします。ローカルポートを公開し、HTTP 応答を確認してテスト用リソースを削除します。"
tags: ["ドッカー", "容器", "コンテナリゼーション", "デボップス", "はいび", "ポータビリティ", "効率", "セキュリティ", "さいぜんのそち", "Dockerfile（ドッカーファイル", "ベースイメージ", "環境変数", "ボリュームマウント", "ルートユーザー", "最新画像", "ソフトウェア開発", "コンテナイメージ", "Docker Hub（ドッカーハブ", "コンテナオーケストレーション", "クーベルネッツ"]
cover: "/img/cover/A_3D_animated_image_of_a_secure_well-organized_container.webp"
coverAlt: "Dockerのロゴが描かれた安全で整ったコンテナを、ソフトウェアエンジニアリングやDevOpsに関連する様々なツールや機材が囲んでいる3Dアニメーション画像です。"
coverCaption: ""
---

**Dockerコンテナの構築方法**について

Dockerは、ポータブルで簡単にデプロイ可能なアプリケーションを作成するために使用できる強力なツールです。このガイドでは、Dockerコンテナを作成し構築するための基本的な手順を説明します。また、Dockerコンテナを効率的で安全、かつ使いやすくするためのベストプラクティスとヒントについても説明します。

## Dockerを理解する

Dockerコンテナの構築を始める前に、Dockerとは何か、どのように動作するのかを理解しておくことが重要です。

Docker イメージには、対応する OS と CPU アーキテクチャ向けのコードと依存関係が入ります。コンテナはイメージから起動します。Linux コンテナは Linux カーネルを共有します。起動前にマウントと権限を確認します。

コンテナは軽量でデプロイが容易なため、アプリケーションの構築やデプロイによく使われる選択肢です。Dockerを使えば、シンプルなコマンドラインインターフェイスでコンテナを作成、管理、実行することができます。

## Dockerイメージの構築

以下は、Dockerイメージを作成するための基本的な手順です：

1. **Dockerfile を作成する**。
2. **イメージをビルドする**。
3. **コンテナを実行する**。

ローカルの Docker Engine 28 以降か、Linux コンテナモードの最新 Docker Desktop を使います。Windows では Docker 統合を有効にした WSL の端末を使います。インターネット接続、Bash または Zsh、curl が必要です。

### ステップ1：Dockerfileの作成

Docker にクライアントとサーバーの両方が表示されることを確認します。空のディレクトリを作ります。同名のディレクトリがあれば別の名前を選びます。ページを `index.html`、ビルド手順を `Dockerfile` として同じ場所に保存します。

```bash
docker version
mkdir sos-nginx-lab && cd sos-nginx-lab
```

```html
<!doctype html>
<html lang="ja">
<meta charset="utf-8">
<title>sos-nginx-lab</title>
<p>nginx のテストは動作中です。</p>
</html>
```

```dockerfile
FROM ubuntu:24.04
RUN apt-get update && apt-get install -y --no-install-recommends nginx \
    && rm -rf /var/lib/apt/lists/*
COPY index.html /var/www/html/
EXPOSE 80
CMD ["nginx", "-g", "daemon off;"]
```

このDockerfileを分解してみましょう：

- `FROM ubuntu:24.04`.
- `RUN`は、パッケージリストを更新し、nginx Web サーバーをインストールします。
- `COPY index.html /var/www/html/`は、index.html ファイルをコンテナの Web ルートにコピーします。
- `EXPOSE 80`. この命令はコンテナのポート 80 を記録します。ホスト上には公開しません。[Dockerfile リファレンス](https://docs.docker.com/reference/dockerfile/#expose)を参照してください。
- `CMD ["nginx", "-g", "daemon off;"]`は、nginxサーバーを起動し、フォアグラウンドで実行します。

### ステップ2: イメージを構築する

両方のファイルがあるディレクトリからビルドします。ドットは現在のディレクトリを指定し、`-t` はイメージに名前を付け、`--pull` は現在のベースイメージを確認します。

```bash
docker build --pull -t sos-nginx-lab:local .
```

### ステップ3：起動、確認、後片付け

コンテナを起動し、HTTP リクエストを送ります。`--pull=never` ではローカルイメージが必要です。HTTP 200 と保存したページが返ることを確認します。既定のネットワーク設定では IPv4 ループバックに公開します。旧版での注意点は [Docker のポート公開リファレンス](https://docs.docker.com/engine/network/port-publishing/)を参照してください。

```bash
docker run --pull=never -d --name sos-nginx-lab -p 127.0.0.1:8080:80 sos-nginx-lab:local
curl -fsS -i --retry 5 --retry-connrefused --retry-delay 1 http://127.0.0.1:8080/
```

ポート 8080 が使用中なら、ホストの空きポートに変更して URL も合わせます。ページが開かない場合は `docker logs sos-nginx-lab` を確認します。テスト後はコンテナを停止し、コンテナとテスト用イメージを削除します。

```bash
docker stop sos-nginx-lab
docker rm sos-nginx-lab
docker image rm sos-nginx-lab:local
```

## ベストプラクティス

Dockerコンテナの構築方法が分かったところで、Dockerコンテナを効率的で安全、かつ使いやすくするためのベストプラクティスをいくつか紹介します。

### 小さなベースイメージを使用する

Dockerコンテナを小さく、かつ高速にデプロイするためには、アプリケーションが必要とする依存関係のみを含む小さなベースイメージを使用することが最善です。例えば、UbuntuやCentOSのような本格的なオペレーティングシステムを使用する代わりに、Alpine LinuxやBusyBoxのような小さなイメージを使用することができます。

### レイヤーを最小化する

古いキャッシュの索引を使わないよう、同じ RUN 命令でパッケージ索引を更新してパッケージをインストールします。

```dockerfile
RUN apt-get update
RUN apt-get install -y apache2
```
対
```dockerfile
RUN apt-get update && apt-get install -y apache2 && rm -rf /var/lib/apt/lists/*
```

### 環境変数を使用する

アプリが読み込むポートなど、機密情報を含まない設定には環境変数を使います。3つの Node.js の例では Yarn Classic のロックファイルと起動スクリプトを前提にします。

```bash
docker run -e PORT=3000 my-app
```
```Dockerfile
FROM node:22-bookworm

# 作業ディレクトリを設定
WORKDIR /app

# package.json と yarn.lock をコンテナにコピー
COPY package.json yarn.lock ./

# 依存関係をインストール
RUN yarn install --frozen-lockfile

# アプリケーションコードをコンテナにコピー
COPY . .

# アプリケーションのポートを公開
ENV PORT=3000
EXPOSE 3000

# アプリケーションを起動
CMD ["yarn", "start"]
```

### ボリュームマウントを使用する

ボリュームマウントは、ホストシステムとDockerコンテナの間でデータを共有するための方法です。これにより、データの管理が容易になり、Dockerコンテナのサイズも小さくなります。たとえば、ボリュームマウントを使用して、ホストシステムとコンテナ間でデータベースファイルを共有することができます。

例
```bash
docker run -v /home/user/app/data:/app/data my-app
```

```Dockerfile
FROM node:22-bookworm

# 作業ディレクトリを設定
WORKDIR /app

# package.json と yarn.lock ファイルをコンテナにコピー
COPY package.json yarn.lock ./

# 依存関係をインストール
RUN yarn install --frozen-lockfile

# 残りのアプリケーションコードをコンテナにコピー
COPY . .

# アプリケーションのポートを公開
ENV PORT=3000
EXPOSE 3000

# アプリケーションを起動
CMD ["yarn", "start"]

# アプリケーションデータ用のボリュームをマウント
VOLUME ["/app/data"]
```

### ルートでの実行を避ける

イメージに適切な非 root ユーザーがなければ作成し、USER で指定します。nginx のテストはパッケージの既定値を使います。テスト以外では root 権限なしでアプリを実行します。

```Dockerfile
FROM node:22-bookworm

# コンテナ実行用のユーザーを作成
RUN useradd --user-group --create-home --shell /bin/false app

# 作業ディレクトリをアプリユーザーのホームに変更
WORKDIR /home/app

# アプリユーザーとして依存関係をインストール
COPY package.json yarn.lock ./
RUN chown -R app:app /home/app
USER app
RUN yarn install --frozen-lockfile --production

# アプリユーザーとしてアプリケーションコードをコピー
COPY --chown=app:app . .

# ポートを公開
ENV PORT=3000
EXPOSE 3000

# アプリユーザーとしてアプリケーションを起動
CMD ["yarn", "start"]
```

### 画像を最新の状態に保つ

保守対象のベースと最新のパッケージ索引で再ビルドします。新しいイメージをテストして古いコンテナを置き換えます。ベースを更新しても、実行中のコンテナは更新されません。アプリの依存関係は別途確認します。

```dockerfile
FROM ubuntu:24.04
RUN apt-get update && apt-get install -y --no-install-recommends nginx \
    && rm -rf /var/lib/apt/lists/*
COPY index.html /var/www/html/
EXPOSE 80
CMD ["nginx", "-g", "daemon off;"]
```

## もっと勉強しよう
### Docker ドキュメント
[Docker](https://www.docker.com/)は、コンテナでアプリケーションを構築、出荷、実行するためのオープンソースのプラットフォームです。Dockerドキュメントのウェブサイトでは、さまざまなオペレーティングシステムやユースケースでのDockerのインストール、設定、および使用方法に関する詳細な情報を提供しています。また、Docker API、Docker CLIコマンド、およびトラブルシューティングのヒントに関する情報も含まれています。

Dockerドキュメントの有用なセクションには、以下のようなものがあります：

- [Docker を始める](https://docs.docker.com/get-started/)
- [Docker CLI リファレンス](https://docs.docker.com/engine/reference/commandline/cli/)
- [Docker API リファレンス](https://docs.docker.com/engine/api/v1.41/)
- [Docker Compose リファレンス](https://docs.docker.com/compose/compose-file/)
- [Dockerfile リファレンス](https://docs.docker.com/engine/reference/builder/)

Dockerのドキュメントは、Dockerの使い方を学び、遭遇した問題のトラブルシューティングを行うための素晴らしいリソースとなります。

### Docker Hub（ドッカーハブ
[Docker Hub](https://hub.docker.com/)は、Dockerイメージを保存、共有、管理することができるクラウドベースのリポジトリです。Docker Hubには、パブリックリポジトリとプライベートリポジトリのほか、自動ビルドとワークフローが含まれています。Docker Hubは、独自のDockerイメージを保存するだけでなく、一般的なソフトウェアアプリケーションやツールのビルド済みイメージを探すのにも使用できます。

Docker Hubの便利な機能には、以下のようなものがあります：

- [Docker イメージを検索する](https://hub.docker.com/search?type=image)
- [リポジトリで Docker イメージを保存・管理する](https://hub.docker.com/repositories)
- Docker Hub の自動ビルド機能は非推奨で、2027年4月1日に廃止されます。サポート対象のビルド手順については[移行ガイド](https://docs.docker.com/docker-hub/repos/manage/builds/migrate/)を参照してください。

Docker HubはDockerを扱う上で欠かせないツールであり、Dockerイメージの管理や共有にかかる時間や労力を大幅に削減することができます。


## まとめ

Dockerは、アプリケーションをよりポータブルで効率的に、そして簡単にデプロイできるようにするための強力なツールです。これらのベストプラクティスとヒントに従うことで、安全で、使いやすく、迅速にデプロイできるDockerコンテナを作成することができます。新しいアプリケーションを構築する場合でも、既存のアプリケーションをDockerに移行する場合でも、これらの手順はDockerコンテナの構築を開始するのに役立つことでしょう。

