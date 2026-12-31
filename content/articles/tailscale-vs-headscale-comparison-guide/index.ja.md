---
title: "TailscaleとHeadscaleの比較"
date: 2026-05-24
lastmod: 2026-12-31
toc: true
draft: false
description: "TailscaleとHeadscaleのホスティング方式、ID管理、機能、費用、運用、サポートを比較し、用途に合うWireGuardメッシュVPNを選びます。"
genre: ["VPN", "ネットワークセキュリティ", "セルフホスティング", "WireGuard", "ゼロトラスト", "メッシュネットワーク", "オープンソース", "クラウドインフラ", "リモートアクセス", "ネットワーク管理"]
tags: ["TailscaleとHeadscaleの比較", "HeadscaleとTailscaleの比較", "セルフホスト型VPN", "WireGuard VPN", "メッシュVPN", "ゼロトラストネットワーク", "Tailscaleの代替", "Headscaleのセットアップ", "VPN比較", "オープンソースVPN", "Tailscaleの料金", "Headscaleの機能", "WireGuardメッシュ", "プライベートネットワーク", "VPNの性能", "Tailscaleの機能", "Headscaleのインストール", "メッシュネットワーク", "安全なリモートアクセス", "VPNセキュリティ", "ネットワークの調整", "tailnet", "VPNの導入", "企業向けVPN", "ホームラボ向けVPN", "セルフホスト型ネットワーク", "Tailscaleの費用", "HeadscaleとDocker", "VPN管理", "WireGuard調整サーバー"]
cover: "/img/cover/tailscale-vs-headscale-comparison-guide.webp"
coverAlt: "暗い背景に、光る線でデバイス同士を結んだメッシュネットワークのイラスト。デバイスは鮮やかな色のアイコンで描かれ、安全な接続を表しています。"
coverCaption: ""
---

## はじめに

**Tailscale** は、[WireGuard](https://www.wireguard.com/) メッシュ VPN の調整サービスを運用します。**Headscale** を使うと、各端末で Tailscale クライアントを使いながら、互換性のある調整サーバーを自分で運用できます。サービスの運用を任せるか、サーバー、データ、復旧を自分で管理するかを選びます。

どちらの構成もピア同士の直接接続に対応します。中継が必要な場合、通信経路は中継の設定と、双方の端末から到達できるサーバーによって決まります。

______

## メッシュVPNとWireGuardの仕組み

比較に入る前に、基盤となる技術を確認します。

### WireGuardとは？

**WireGuard**は、次の特長を持つ高性能なVPNプロトコルです。
- **高い性能:** OpenVPNの最大10倍の速度
- **小さな攻撃対象領域:** コードは約4,000行（OpenVPNは100,000行以上）
- **新しい暗号技術:** Curve25519、ChaCha20、Poly1305
- **Linuxカーネルに内蔵:** Linux 5.6（2020年）以降

### メッシュVPNとは？

**メッシュVPN**は、すべてのトラフィックを中央サーバーに通す方式とは異なり、デバイス間にピアツーピア接続を確立します。
- **直接接続:** 可能な場合はデバイス同士が直接接続する
- **NATトラバーサル:** ファイアウォールやNATを自動的に通過する
- **遅延の低減:** 中央サーバーを経由する余分なホップがない
- **性能の向上:** ピア間で利用できる帯域を最大限に使う

### 調整サーバーの役割

WireGuard自体はプロトコルです。メッシュVPNの構築には、次の役割を担う**調整サーバー**（コントロールプレーン）が必要です。
- デバイスの認証と認可を管理する
- ピアの公開鍵を配布する
- NATトラバーサルとピアの検出を支援する
- アクセス制御ポリシーを管理する
- ネットワーク内のDNS名前解決を提供する

**Tailscale**と**Headscale**は、どちらもこれらの処理を担う調整サーバーです。

______

## TailscaleとHeadscaleの概要

| 比較項目 | Tailscale | Headscale |
| --- | --- | --- |
| **コントロールプレーン** | Tailscale がサービスをホストし、保守する | 自分でサーバーをホストし、保守する |
| **ライセンス** | 一部のクライアントコンポーネントがオープンソースのホスト型サービス | サーバーに BSD 3-Clause ライセンスを適用 |
| **クライアントソフトウェア** | Tailscale クライアント | 互換性のある Tailscale クライアント |
| **ネットワークの範囲** | 管理コンソールで管理する tailnet | Headscale サーバーごとに 1 つの tailnet |
| **費用** | 該当するプラン料金と利用料金 | ホスティング費用、帯域幅の費用、担当者の工数 |

______

{{< section-alias "今後のロードマップと開発状況" "tailscaleのロードマップ2026年" "headscaleの状況2026年" >}}

## 機能の詳細比較

以下では、Tailscale のホスト型サービスと **Headscale v0.29.9** を比較します。利用する Tailscale プランとクライアントのプラットフォームでの制限を確認してください。Headscale を導入する場合は、サーバーのバージョンに対応する文書を参照し、使う予定のクライアントとポリシーをテストしてください。[Tailscale の機能に関する文書](https://tailscale.com/docs/features) · [Headscale v0.29.9 の機能一覧](https://github.com/juanfont/headscale/blob/v0.29.9/docs/about/features.md)

### 基本的なネットワーク機能

| 機能 | Tailscale | Headscale v0.29.9 |
| --- | --- | --- |
| **WireGuard メッシュと NAT 越え** | 対応 | Tailscale クライアントで対応 |
| **サブネットルーターと出口ノード** | 対応 | 対応 |
| **経路のフェイルオーバー** | 冗長構成のルーターが同じプレフィックスを広告 | 同じプレフィックスの経路に切り替え可能。制御サーバーの復旧は別途計画する |
| **MagicDNS とスプリット DNS** | 対応 | 対応。必要に応じて DNS レコードを追加できる |
| **IPv4 と IPv6** | 対応 | 対応 |

[Headscale の経路フェイルオーバー](https://headscale.net/stable/ref/routes/#high-availability)を参照してください。

### アクセス制御とセキュリティ

| 機能 | Tailscale | Headscale v0.29.9 |
| --- | --- | --- |
| **アクセス制御リスト（ACL）、Grants、タグ** | 対応 | 対応。ポリシーの構文には制限がある |
| **ID プロバイダー** | 対応するプロバイダーによるマネージドサインイン | OIDC による登録に対応。OIDC のグループクレームは ACL グループに反映されない |
| **端末のセキュリティ状態に基づくルール** | 使用できる属性はプランによって異なる | 非対応 |
| **Tailnet Lock** | 対応 | 非対応 |

[Headscale のポリシー制限](https://headscale.net/stable/ref/policy/)、[Headscale の OIDC 対応](https://headscale.net/stable/ref/oidc/)、[Tailscale の Tailnet Lock](https://tailscale.com/docs/features/tailnet-lock)を参照してください。

### 管理と運用

| 機能 | Tailscale | Headscale v0.29.9 |
| --- | --- | --- |
| **管理** | ホスト型の管理コンソールと REST API | サーバーのコマンドライン、REST API、gRPC API。コミュニティ製のウェブ管理画面は別プロジェクト |
| **モバイルクライアント** | Android 版と iOS 版の Tailscale | 同じアプリを使い、独自の調整サーバーに接続するよう設定 |
| **ネットワークフローログ** | 対象プランで利用可能 | 非対応。診断にはサーバーとクライアントのログを使う |

[Headscale の API 文書](https://headscale.net/stable/ref/api/)と [Tailscale のネットワークフローログ](https://tailscale.com/docs/features/logging/network-flow-logs)を参照してください。

### 高度な機能

| 機能 | Tailscale | Headscale v0.29.9 |
| --- | --- | --- |
| **Tailscale SSH** | 互換性のあるクライアントで対応 | 対応。クライアントのプラットフォームと SSH ポリシーを確認する |
| **Taildrop と Taildrive** | 対応 | 対応 |
| **Serve と Funnel** | Serve で非公開共有、Funnel で一般公開 | このリリースではどちらも非対応 |
| **DERP** | Tailscale の中継サーバー一覧を使用。独自の中継も選べる | 既定で Tailscale の中継サーバー一覧を使用。内蔵または独自の DERP 中継も選べる |
| **Peer Relay** | 設定済みで到達可能な中継端末が必要 | 互換性のあるクライアントと中継ポリシーで対応 |

______

## 料金比較（2026年）

### Tailscaleの料金

現在のプランで、ユーザー数とリソースの上限、利用できる機能、課金条件を確認してください。**Personal** プランは個人利用なら無料です。公開されている条件では、ユーザーは最大 6 人、ユーザーの端末数は無制限で、タグ付きリソースには別枠があります。有料で導入する場合は、対象プランの条件に基づいて規模を決めてください。[Tailscale の料金](https://tailscale.com/pricing)

### Headscaleの費用

Headscale にソフトウェアのライセンス料はかかりません。**ホスティング、中継の帯域幅、監視、バックアップ、担当者の工数**を予算に含めます。総費用を比較する際は、復旧作業や、別途運用する認証基盤と中継基盤の費用も含めてください。

______

## 性能比較

{{< section-alias "実環境での性能ベンチマーク2026年" "スループットテストピアツーピア" "遅延テスト" >}}

### 遅延とスループット

**直接接続**では、ピア間で UDP を使って WireGuard の通信をやり取りします。通信の両端、クライアントのバージョン、ネットワーク条件が同じ場合、調整サーバーを替えただけでは速度差を予測できません。端末の CPU、経路の容量、ネットワーク条件が結果に影響します。直接経路では中継を経由しないため、通常は遅延が小さく、スループットが高くなります。 [Tailscale の接続方式](https://tailscale.com/docs/reference/connection-types)

**中継接続**では、同じエンドツーエンド暗号化済みの通信を別の端末経由で送ります。Tailscale クライアントは通常、まず **DERP** 経由で接続し、その後 UDP での直接接続を試します。直接接続に失敗した場合、設定済みで到達可能な **Peer Relay** があれば使用します。利用できる Peer Relay がなければ、DERP 経由の接続を続けます。距離、利用できる帯域幅、中継の負荷は遅延とスループットに影響します。Headscale は既定で Tailscale の DERP 中継サーバー一覧を使います。内蔵または独自の中継も追加できます。ほかの中継をすべて取り除くと、1 台だけの内蔵 DERP サーバーが単一障害点になります。[Headscale の DERP 設定](https://headscale.net/stable/ref/derp/)

自分の環境で経路を比較するには、`tailscale ping <peer>` を実行し、転送中に `tailscale status` を確認してください。最初の応答が DERP 経由で、次に直接接続で応答があれば、経路が切り替わったと判断できます。同じ両端、クライアントのバージョン、方向で同じ転送を繰り返します。確認した経路ごとに往復時間とスループットを記録してください。通信が中継経由のままなら、両端で `tailscale netcheck` を実行してください。[Tailscale のコマンドラインリファレンス](https://tailscale.com/docs/reference/tailscale-cli)

{{< section-alias "リソース使用量" >}}

### スケーラビリティ

Headscale は **SQLite** を推奨しています。PostgreSQL のサポートは保守モードです。ノード数、経路の変更、端末の入れ替え、中継の通信量を実環境に合わせた試験運用で確認し、導入規模を決めてください。[Headscale のよくある質問](https://headscale.net/stable/about/faq/)

______

## セキュリティ比較

### インフラのセキュリティ

| 比較項目 | Tailscale | Headscale |
| --- | --- | --- |
| **制御サーバーのセキュリティ** | Tailscale がホスト型サービスを保守 | ホスト、TLS、設定、管理アクセスを自分で保護 |
| **ピア間の通信** | WireGuard がデータをエンドツーエンドで暗号化 | クライアント側で同じ WireGuard 暗号化を使用 |
| **ノードの承認** | Tailnet Lock を有効にすると、信頼済みノードによる署名が加わる | Tailnet Lock は非対応 |

### プライバシーの考慮事項

Headscale では、**調整用データベース**の保存場所を選べます。ID プロバイダー、インフラ事業者、利用する第三者の中継サービスが処理するメタデータも考慮してください。例えば、クライアントが DERP を必要とすると、既定の中継サーバー一覧は Tailscale の中継先を案内します。直接経路でも中継経路でも、ピアはデータをエンドツーエンドで暗号化します。[Headscale の DERP 設定](https://headscale.net/stable/ref/derp/) · [Tailscale の接続方式](https://tailscale.com/docs/reference/connection-types)

______

## セットアップと導入の比較

### Tailscaleのセットアップ手順

**所要時間:** 5〜10分

1. [tailscale.com](https://tailscale.com/)で**アカウントを作成**
2. 各デバイスに**クライアントをインストール**（コマンド1つ、またはアプリをダウンロード）
3. OAuthで**認証**（Google、Microsoft、GitHubなど）
4. **ACLを設定**（任意。後から設定可能）
5. **完了！** ネットワークをすぐに利用できます

**インストール例（Linux）:**

> **実行前にインストーラーを確認してください。** 一時ファイルにダウンロードして内容を確認し、ホストのディストリビューションとパッケージの取得元を確認します。インストール後は `tailscale version` と `tailscale status` を実行して結果を確認します。インストールに失敗した場合は、ディストリビューションのパッケージマネージャーでパッケージを削除し、システムのバックアップからパッケージを以前の状態に戻します。

```bash
curl -fsSL https://tailscale.com/install.sh -o /tmp/tailscale-install.sh
less /tmp/tailscale-install.sh
sh /tmp/tailscale-install.sh
sudo tailscale up
```

### Headscaleのセットアップ手順

**所要時間:** 30〜90分（初回）

1. **サーバーを用意**（パブリックIPを持つVPS、RAM 1GB以上を推奨）
2. **DNSを設定**（サーバーを指すAレコード）
3. **Headscaleをインストール**（パッケージマネージャーまたはDockerを使用）
4. **Headscaleを設定**（config.yamlにサーバーURL、データベースなどを指定）
5. **TLS証明書を設定**（Let's Encryptを推奨）
6. **Headscaleサービスを起動**
7. CLIで**ユーザーを作成**：`headscale users create alice`
8. 各デバイスに**Tailscaleクライアントをインストール**
9. 独自の調整サーバーを使うように**クライアントを設定**
10. Web認証または事前認証キーで**ノードを登録**
11. **ACLを設定**（policy.jsonファイル）

**Headscaleのインストール例（Ubuntu）:**
```bash
# Headscaleをインストール
curl -fsSL https://github.com/juanfont/headscale/releases/download/v0.29.9/headscale_0.29.9_linux_amd64.deb -o headscale.deb
sudo apt install ./headscale.deb

# Headscaleを設定
sudo nano /etc/headscale/config.yaml
# server_urlをhttps://headscale.example.comに設定

# サービスを起動
sudo systemctl enable --now headscale

# ユーザーを作成
headscale users create myuser

# クライアント端末で
sudo tailscale up --login-server=https://headscale.example.com
```

OIDC を使わずに登録するには、クライアントが表示する登録 URL を開き、サーバーで端末を承認します。[Headscale のウェブ認証](https://headscale.net/stable/ref/registration/#web-authentication)

**セットアップのしやすさ:** 初期セットアップは**Tailscale**の方が大幅に簡単です。

______

## 運用の難易度

### 日常の管理

| 作業 | Tailscale | Headscale |
| --- | --- | --- |
| **アップグレード** | Tailscale がホスト型のコントロールプレーンを更新。クライアントと端末の更新は自分で管理 | Headscale、ホスト、クライアントを自分で更新 |
| **バックアップ** | Tailscale が自社サービスのバックアップを担当。tailnet のポリシーと導入時の設定は自分で控えを保管 | データベース、設定、ポリシー、サーバー鍵を自分でバックアップ |
| **復旧** | Tailscale がサービスを復旧。認証基盤へのアクセスと端末は自分で復旧し、経路とポリシーを確認 | 調整サービスの状態と自前の中継を復元し、クライアント、経路、ポリシーを確認 |

### 保守の負担

**Tailscale。** tailnet ポリシーの控えを保管し、ID プロバイダー、端末、サブネットルーター、出口ノードの復旧計画を用意します。調整サービスの停止中も、状態をキャッシュして有効な鍵を持つ稼働中の端末は、既知のピアに接続できる場合があります。新規登録とポリシーの変更には調整サービスが必要です。[Tailnet ポリシーの文書](https://tailscale.com/docs/features/tailnet-policy-file) · [Tailscale の調整サービス停止時の動作](https://tailscale.com/docs/reference/coordination-server-down) · [Tailscale プラットフォームのセキュリティ](https://tailscale.com/security)

**Headscale。** アップグレード前にサービスを停止し、データベースと設定を別のホストにバックアップします。個別に保存したポリシーファイルとサーバー鍵、標準ディレクトリの外にある TLS や OIDC のシークレットも含めます。文書に記載された順序で安定版のマイナーリリースをたどり、それぞれ最新のパッチ版を使います。設定の変更点はリリースノートで確認してください。バックアップに頼る前に、対応する時点のデータベースと設定を復元できるか試します。復旧後は、登録、アクセスルール、経路、DNS、中継接続を 1 件確認します。[Headscale のアップグレードとバックアップの手引き](https://headscale.net/stable/setup/upgrade/)

Headscaleを自分で運用する場合は、[バックアップと復元の訓練](/articles/headscale-backup-restore-drill/)を行い、代替ホストでクライアントの再接続、DNS、経路、アクセスポリシーを確認してください。

**監視。** 担当者を決め、コントロールプレーンへの接続可否、TLS 証明書の有効期限、バックアップの失敗を確認します。通知は Headscale サーバーとは別の経路で送信します。[Headscale のメトリクス用エンドポイント](https://headscale.net/stable/ref/debug/)は公開しません。

______

## 用途別の選び方

### Tailscaleが向いている場合

コントロールプレーンの運用を事業者に任せたい場合、Tailnet Lock や Funnel などの機能が必要な場合、または商用サポート契約が必要な場合は **Tailscale** を選びます。必要な機能やサポートが対象プランで利用できるか確認し、クライアントの更新と端末の復旧を担当する人を決めてください。

### Headscaleが向いている場合

調整用データベースを自分でホストし、サーバーのパッチ適用、中継へのアクセス維持、復旧テストを担う運用担当者を確保できるなら、**Headscale** を選びます。移行前に、必要な機能とクライアントのプラットフォームをすべて試してください。

### ハイブリッド構成：両方を使う

組織によっては、**両方のソリューション**を使います。

1. **本番環境にはTailscale** - 重要なインフラにSLAとサポートを付ける
2. **開発・テストにはHeadscale** - 開発環境の費用を抑える
3. **技術職以外のユーザーにはTailscale** - スタッフが使い始めやすい
4. **技術チームにはHeadscale** - セルフホスティングに慣れたエンジニアが運用する

______

## 移行シナリオ

### TailscaleからHeadscaleへの移行

**移行の目的:** 費用削減、データ主権の確保、管理範囲の拡大

**手順:**
1. Headscaleサーバーを導入して動作を検証する
2. 重要度の低いデバイスの一部でHeadscaleをテストする
3. TailscaleからACLをエクスポートし、Headscale向けに調整する
4. デバイスをHeadscaleの調整サーバーに段階的に移行する
5. DNS設定とサブネットルートを更新する
6. Tailscaleの契約を終了する

**課題:**
- 自動移行ツールがない
- すべてのデバイスで再認証が必要
- ACL構文には互換性があるものの、テストが必要

**所要時間:** 構成の複雑さに応じて5〜20時間

### HeadscaleからTailscaleへの移行

**移行の目的:** 運用負担の軽減、企業向け機能の利用、サポートの充実

**手順:**
1. Tailscaleアカウントを作成し、ACLを設定する
2. Tailscaleクライアントをインストールする（同じデバイスなら既存のクライアントを置き換え可能）
3. 各端末を移行先のホスト型 tailnet にサインインさせます。対応するコマンドライン環境では `tailscale login --login-server=https://controlplane.tailscale.com` を実行します
4. 接続とアクセス制御を確認する
5. Headscaleサーバーの運用を終了する

**課題:**
- すべてのデバイスで再認証が必要
- 一部のユーザーはTailscaleアカウントが必要になる場合がある（メールまたはSSO）
- 変更管理とユーザーへの周知が必要

**所要時間:** 規模に応じて2〜8時間

______

## コミュニティとエコシステム

### Tailscaleのエコシステム

| リソース | 提供状況 |
|----------|--------------|
| **公式ドキュメント** | ✅ 内容が充実しており、継続的に更新 |
| **コミュニティフォーラム** | ✅ 活発なフォーラムにTailscaleのスタッフも参加 |
| **Discordサーバー** | ✅ 活発で、スタッフの反応が早い |
| **GitHub Issues** | ❌ クローズドソース（フィードバックはフォーラム経由） |
| **Stack Overflow** | ✅ 活発なタグがあり、質問は2,000件以上 |
| **YouTubeチュートリアル** | ✅ 公式とコミュニティのコンテンツがある |
| **連携機能** | ✅ Docker、Kubernetes、Terraform、Synology、QNAPなど |

### Headscaleのエコシステム

| リソース | 提供状況 |
|----------|--------------|
| **公式ドキュメント** | ✅ 内容が充実しており、コミュニティが管理 |
| **コミュニティフォーラム** | ⚠️ GitHub Discussionsをフォーラムとして使用 |
| **Discordサーバー** | ✅ 活発なコミュニティサーバーがある |
| **GitHub Issues** | ✅ オープンソースで、課題管理が活発（スター38.9k以上） |
| **Stack Overflow** | ⚠️ 比較的小規模なコミュニティ（質問は約100件） |
| **YouTubeチュートリアル** | ⚠️ コミュニティが作成したコンテンツがある |
| **Web UI** | ⚠️ コミュニティ製の選択肢が複数ある（Headscale-UI、Headplane、ouroboros） |
| **Kubernetesオペレーター** | ⚠️ コミュニティが保守するオペレーターがある |

**コミュニティの規模（2026年）:**
- **Tailscale:** 活動中のコミュニティメンバーが100,000人以上で、資金力のある企業が支援
- **Headscale:** 活動中のコミュニティメンバーが10,000人以上のオープンソースプロジェクト

______

## 高度な設定例

### Docker ComposeでHeadscaleを動かす

```yaml
version: '3'
services:
  headscale:
    image: headscale/headscale:0.29.9
    container_name: headscale
    restart: unless-stopped
    ports:
      - "127.0.0.1:8080:8080"  # API/ウェブ
      - "443:443"              # HTTPS
      - "3478:3478/udp"        # STUN
    volumes:
      - ./config:/etc/headscale
      - ./data:/var/lib/headscale
    command: serve
    environment:
      - TZ=UTC
```

### HeadscaleのACL設定例

```json
{
  "groups": {
    "group:admin": ["alice@", "bob@"],
    "group:developers": ["charlie@", "diana@"]
  },
  "hosts": {
    "production-db": "100.64.0.10/32",
    "staging-db": "100.64.0.20/32"
  },
  "acls": [
    {
      "action": "accept",
      "src": ["group:admin"],
      "dst": ["*:*"]
    },
    {
      "action": "accept",
      "src": ["group:developers"],
      "dst": ["staging-db:5432", "autogroup:self:*"]
    }
  ]
}
```

### Tailscaleクライアントの設定（Headscaleを使用）

```bash
# Linux
sudo tailscale up \
  --login-server=https://headscale.example.com \
  --accept-routes \
  --advertise-tags=tag:server

# 事前認証キーを使用
headscale preauthkeys create --user engineering --expiration 1h

sudo tailscale up \
  --login-server=https://headscale.example.com \
  --authkey=<YOUR_AUTH_KEY>
```

______

## よくある問題のトラブルシューティング

### Tailscaleの問題

| 問題 | 解決方法 |
|---------|----------|
| **調整サーバーに接続できない** | ファイアウォールの設定とインターネット接続を確認する |
| **直接接続に失敗する** | 両方の端末で `tailscale netcheck` を実行します。`tailscale status` で使用中の中継経路を確認します |
| **遅延が大きい** | 中継を介さずに直接接続が確立しているか確認する |
| **鍵の有効期限が切れた** | 再認証するか、管理コンソールで鍵の有効期限を無効にする |
| **ACLが通信をブロックする** | ACLルールを見直し、設定をテストする |

### Headscaleの問題

| 問題 | 解決方法 |
|---------|----------|
| **ノードを登録できない** | HeadscaleのURLにアクセスできるか確認し、TLS証明書を確認する |
| **DNSの名前解決に失敗する** | config.yamlでMagicDNSが正しく設定されているか確認する |
| **DERP中継が動作しない** | STUNポート（3478/udp）が開いているか確認し、DERP設定を確認する |
| **再起動後にノードがオフラインになる** | クライアントがシステム起動時に自動起動するよう設定されているか確認する |
| **ACLの変更が反映されない** | Headscaleの設定を再読み込みする：`systemctl reload headscale` |
| **データベースが破損した** | 検証済みのバックアップからデータベースと対応する設定を復元します |

### デバッグコマンド

```bash
# Tailscaleの診断
tailscale status
tailscale netcheck
tailscale ping <hostname>
tailscale debug derp

# Headscaleの診断
headscale nodes list
headscale nodes list-routes
journalctl -u headscale -f  # ログを表示
```

______

## セキュリティのベストプラクティス

### 両方に共通する対策

1. **鍵の有効期限を設定する** - 定期的な再認証を必須にする
2. **最小権限の原則を適用する** - ACLで必要最小限のアクセス権を付与する
3. **インフラのノードにタグを付ける** - ユーザーのデバイスとサーバーを分ける
4. **MFAを有効にする** - ユーザーのログインに多要素認証を必須にする
5. **ログを確認する** - 利用中の構成で取得できる監査ログと診断ログを確認する
6. **クライアントを最新に保つ** - セキュリティパッチを速やかに適用する

### Headscale固有のセキュリティ対策

1. **サーバーOSを堅牢化する** - CISベンチマークに従い、不要なサービスを無効にする
2. **Let's Encryptを使う** - TLS証明書の管理を自動化する
3. **fail2banを導入する** - 総当たり攻撃を防ぐ
4. **定期的にバックアップする** - データベースを別の場所にバックアップする処理を自動化する
5. **速やかに更新する** - Headscaleのリリースを確認し、セキュリティパッチを把握する
6. **ネットワークを分割する** - Headscaleサーバーを管理用VLANに隔離する
7. **ファイアウォールを有効にする** - 必要なポート（443、3478/udp）だけを公開する

______

## 結論

調整サービスの運用を任せるなら **Tailscale**、調整と復旧を自分で管理するなら **Headscale** を選びます。必要な機能と、端末が実際に使う通信経路を基準に判断します。切り替え前に、各ネットワークから代表的な接続を 1 件ずつテストしてください。

______

## 参考文献とリソース

1. [Tailscale公式サイト](https://tailscale.com/)
2. [Tailscaleドキュメント](https://tailscale.com/kb/)
3. [Headscale公式ドキュメント](https://headscale.net/)
4. [HeadscaleのGitHubリポジトリ](https://github.com/juanfont/headscale)
5. [WireGuard公式サイト](https://www.wireguard.com/)
6. [Tailscaleブログ：Tailscaleの仕組み](https://tailscale.com/blog/how-tailscale-works/)
7. [NISTのゼロトラストアーキテクチャ](https://csrc.nist.gov/publications/detail/sp/800-207/final)
8. [WireGuardの技術ホワイトペーパー](https://www.wireguard.com/papers/wireguard.pdf)
