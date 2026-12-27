---
title: "LinuxでNVIDIA GPUとSuprnovaを使ってNEBをマイニングする方法"
date: 2026-11-28
lastmod: 2026-12-27
toc: true
draft: false
description: "LinuxとNVIDIA GPUでNEBを採掘します。Suprnova、HeroMiners、2Miners、LuckyPoolのTLSアドレス、手数料、最低支払額を比較します。"
genre: ["GPUマイニング", "Linux"]
tags: ["NEBマイニング", "Neural Engine Byte", "Suprminer", "Suprnova", "RTX 3070", "プール報酬の支払い"]
cover: "/img/cover/neb-gpu-pool-payout.webp"
coverAlt: "GPUが提出したシェア、プールでの報酬計上、ウォレットへの支払いというNEBのプールマイニングの3段階。"
coverCaption: ""
---

**LinuxでNeural Engine Byte (NEB) をマイニングするには、SuprminerにNEBの公開受取アドレスを指定し、Suprnovaのプールマイニング用TLSポート (7806) に接続します。** まず、マイニングソフトでシェアが承認されたことを確認します。次に、プールで同じアドレスの下にワーカーが表示されることを確認します。2026年11月のテストでは、GeForce RTX 3070の3枚すべてで両方を確認できました。このテストは12月のネットワーク更新前にSuprminer v1.9.63で行いました。[Suprnovaの設定ガイド](https://neb.suprnova.cc/StartMining.html)

## 要点

- プールに渡すのは **公開受取アドレス** だけです。暗号化したウォレットファイルとパスワードは、信頼できるコンピューターに保管します。
- **選択した各GPUでシェアが承認されたこと** と、Suprnova上のワーカー名を確認します。
- 予備のプールを選ぶ前に、[NEBマイニングプールのアドレス](#compare-neb-mining-pools)を比較します。
- 報酬が **未確認から支払い可能に変わるまで** を追跡してから、使えるコインとして数えます。

## 始める前に

- **ハードウェアと所要時間**。この手順では、x86-64 LinuxとNVIDIA RTX 3070を使います。ここで指定するマイニングソフトのバージョンは、GTX 16シリーズとRTX 20〜50シリーズに対応し、NVIDIAドライバー610以降を推奨しています。ドライバーが正常に動作していれば、セットアップに約15〜30分を見込み、シェアの承認と報酬の支払いには別途時間を見込んでください。シェルと、ユーザーが書き込めるディレクトリが必要です。マイニングソフトは一般ユーザー権限で実行します。
- **ウォレットとソフトウェア**。ウォレットはNEBプロジェクトが提供し、SuprminerはSuprnovaが別途配布しています。チェックサムファイルが混在しないよう、ダウンロードしたファイルは別々のディレクトリに保存します。[NEBウォレットのリリース](https://github.com/SilasEigen/neb/releases/tag/v1.2.0) · [以下の手順で使うSuprminerのリリース](https://github.com/ocminer/suprminer/releases/tag/v1.9.120)
- **GPUの選択**。まず、テストに使うGPUでほかの処理を停止します。次に `nvidia-smi -L` を実行し、各GPUのUUIDを記録します。以下のシェルの例ではGPUを1枚使います。プールでは、1つのワーカーで複数のGPUを使えます。[SuprminerのNEBガイド](https://github.com/ocminer/suprminer/blob/v1.9.120/docs/NEB_RELEASE_GUIDE.md)

## 1. ウォレットを作成し、受取アドレスを保存する

信頼できるコンピューターで、使用するOS向けの **NEB 1.2.0ウォレットバンドル** をダウンロードします。Linux向けバンドルのリリースには、署名用の鍵、署名済みのチェックサム一覧、アーカイブの署名が含まれています。鍵のフィンガープリントをプロジェクトのリリース手順と照合し、署名とアーカイブを検証してから、バンドルを展開します。ウォレットとマイニングソフトは別々のコンピューターで動かせます。[ウォレットのリリースと検証手順](https://github.com/SilasEigen/neb/blob/v1.2.0/README.md#releases)

公開されているx86-64 Linux向けウォレットには **glibc 2.34以降** が必要です。ウォレットを使うコンピューターで `getconf GNU_LIBC_VERSION` を実行して確認します。x86-64 Linuxでは、[NEB 1.2.0のリリース](https://github.com/SilasEigen/neb/releases/tag/v1.2.0) から取得したアーカイブと、対応する `.sig` および `release-key.asc` を同じディレクトリに置きます。まず鍵の情報を表示します。

```bash
gpg --show-keys --with-fingerprint release-key.asc
```

フィンガープリントを、プロジェクトのリリース手順に記載された **EBF3 A9A0 37BC D121 0464 2A30 D7FC 5241 9E25 BBC4** と照合します。一致した場合に限り、先に進みます。以下の手順では、アーカイブの分離署名を検証してから展開します。

```bash
wallet_archive=neb-1.2.0-linux-x86_64.tar.gz
gpg --import release-key.asc &&
  gpg --verify "$wallet_archive.sig" "$wallet_archive" &&
  tar -xzf "$wallet_archive"
```

`neb-wallet` を含む展開先のディレクトリで、未使用のファイル名を指定してウォレットを作成します。プロジェクトのドキュメントには、以下のコマンドが記載されています。NEBメインネットのウォレットをすでに持っている場合は、作成を省略します。

```bash
umask 077
./neb-wallet --wallet wallet.txt new
./neb-wallet --wallet wallet.txt address
```

**暗号化したウォレットファイルと、そのパスワードをバックアップします。** マイニングリグにコピーするのは、`neb1` で始まる公開アドレスだけです。Suprnovaでは、このアドレスをアカウントとして使います。以下のマイニング用パスワード `x` は、プールに渡すダミーの値です。[NEBウォレットのドキュメント](https://github.com/SilasEigen/neb/blob/v1.2.0/docs/testnet.md#wallet) · [Suprnovaの設定手順](https://neb.suprnova.cc/StartMining.html)

## 2. Suprminerを検証し、データセットを確認する

現在のネットワークでNVIDIA GPUを使う場合は、**Suprminer v1.9.79以降**を使用します。2026年12月9日のブロック30420から、NEBの採掘では試行ごとにKeplerとTESSの両モデルを使用します。[ネットワーク更新に関するSuprminerのリリースノート](https://github.com/ocminer/suprminer/releases/tag/v1.9.79)

マイニングリグ上の空のディレクトリに、[Suprminer v1.9.120のダウンロードページ](https://github.com/ocminer/suprminer/releases/tag/v1.9.120) から `suprminer-1.9.120-linux-x86_64.tar.gz` をダウンロードします。以下のハッシュ値は **このLinux向けNVIDIAビルド専用** です。検証に失敗した場合は、展開せずに中止します。別のリリースを使う場合は、ダウンロードするファイルに対応するハッシュ値を取得します。[公開SHA-256チェックサム](https://github.com/ocminer/suprminer/releases/download/v1.9.120/suprminer-1.9.120-linux-x86_64.tar.gz.sha256)

```bash
archive=suprminer-1.9.120-linux-x86_64.tar.gz
printf '%s  %s\n' \
  dfd8e43ec85fb52f838008e9ed9acb2d28e5f7f80bd1b03468758d0adfc16362 \
  "$archive" | sha256sum --check --strict - &&
  tar -xzf "$archive" &&
  cd suprminer-1.9.120
```

`nvidia-smi -L` の出力をもとに、GPUのUUIDを設定します。Suprminer v1.9.120は、初回使用時に `neb-datasets.bin` をダウンロードして検証します。オフラインでインストールする場合は、**16,087,037バイトのメインネット用データセット** を実行ファイルのあるディレクトリにコピーするか、`--neb-dataset /path/to/neb-datasets.bin` を引数として渡します。セルフテストは、両方の処理についてGPUでの計算結果をCPUでの参照結果と比較し、終了します。[データセットのリリース](https://github.com/SilasEigen/neb/releases/tag/v1.0.1) · [マイニングソフトのセルフテストとオフライン用オプション](https://github.com/ocminer/suprminer/blob/v1.9.120/docs/NEB_RELEASE_GUIDE.md)

```bash
export CUDA_VISIBLE_DEVICES='GPU-REPLACE-WITH-YOUR-UUID'
./suprminer-neptune -a neb -d 0 --neb-test
```

## 3. プールに接続し、ワーカーを確認する

以下のアドレスを自分の受取アドレスに置き換え、末尾の `.rig01` はワーカーの識別名として残します。接続エラーを確認できるよう、フォアグラウンドで起動します。**ポート7806では通信を暗号化してプールマイニングを行います。ポート7807を指定すると、報酬の支払い方が異なるソロマイニングになります。** [Suprnovaのポートと設定](https://neb.suprnova.cc/StartMining.html)

```bash
./suprminer-neptune -a neb -d 0 \
  -o stratum+ssl://neb.suprnova.cc:7806 \
  -u YOUR_NEB_ADDRESS.rig01 -p x
```

ここでは、`-a` でNEBを選択し、`-d` で認識されているGPUを選び、`-o` でプールの接続先を指定し、`-u` でアドレスとワーカー名を渡します。GPUを1枚使った実行が成功すると、GPU 0がジョブを受け付けたことが表示され、プールでは自分のアドレスの下に `rig01` というワーカーが表示されます。

3枚での実機テストでは、選択した3つのUUIDをカンマ区切りで `CUDA_VISIBLE_DEVICES` に指定してマイニングソフトから認識できるようにし、`-d 0,1,2` を使いました。これらの番号は、認識されるGPUのリストの並び順に対応します。3枚すべてがシェアを提出し、承認されました。**各GPUの承認済みシェア数を確認** してから、*ワーカー名の接尾辞を除いた* 公開アドレスを [Suprnovaのワーカーダッシュボード](https://neb.suprnova.cc/YourStats.html) に貼り付けます。

### NEBマイニングプールを比較する {#compare-neb-mining-pools}

共同採掘には近くのTLSサーバーを選びます。以下は2026年12月27日時点で各運営者が公開している設定です。例に挙げた4つのポートすべてでTLS接続が成功しました。11月の実機テストではSuprnovaを使用しました。他のプールでシェアの受理や報酬の支払いを確認するには、実際に採掘する必要があります。

| プール | 共同採掘用TLSアドレス | プール手数料 | 最低支払額（NEB） |
|---|---|---|---|
| [Suprnovaの設定](https://neb.suprnova.cc/StartMining.html) | `stratum+ssl://neb.suprnova.cc:7806` | 1% | 0.01 NEB |
| [HeroMinersの設定](https://neb.herominers.com/how-to-mine-neb/) | `stratum+ssl://us2.neb.herominers.com:1120` | 1% | 1 NEB |
| [2Minersの設定](https://neb.2miners.com/help#servers-ssl) | `stratum+ssl://us-neb.2miners.com:19494` | 1% | [1 NEB](https://neb.2miners.com/) |
| [LuckyPoolの設定](https://neb.luckypool.io/how-to-mine) | `stratum+ssl://eu.lproute.com:3370` | 1% | [1 NEB](https://luckypool.io/neb) |

HeroMinersではアカウント登録不要で、NEBアドレスがログイン名になります。共同採掘とソロ採掘に対応し、支払い可能残高が1 NEBに達すると1時間ごとのバッチでNEBを支払います。表と比較する場合は共同採掘を選びます。[HeroMinersの手数料と支払い](https://neb.herominers.com/)

手動でプールを切り替えるにはマイナーを停止します。切り替え先がSuprminerに対応する場合は、`-o`の値をそのプールのTLSアドレスに置き換えます。アドレス、ワーカー名の接尾辞、パスワードの形式はプールのガイドを確認してください。運営者が別のマイナーを案内している場合は、12月の更新に対応するバージョンを使います。再起動後、ログに受理されたシェアが表示されるまで待ち、新しいプールのダッシュボードで公開アドレスを検索します。残高はプールごとに別々です。切り替える前に、元の残高が最低支払額に達しているか確認してください。

## 4. 最初のシェアから報酬の支払いまでを追跡する

以下の支払い手順はSuprnovaに適用されます。

| 表示される状況 | 確認すること |
|---|---|
| **承認済みシェア数は増えるが、残高はまだ表示されない** | シェアは作業の実績を記録するものです。Suprnovaは、プールがブロックを発見したときに、直近Nシェアに応じて支払う方式 (PPLNS) で報酬を配分します。 |
| **ハッシュレートが11月の結果と異なる** | ブロック30420より前は、KeplerとTESSが交互のブロックで異なる速度で動作しました。同じネットワークルールの下で行った試行同士を比較するか、多数のブロックにわたって報酬の計上額を追跡します。 |
| **GPUのセルフテストに失敗するか、すべてのシェアが拒否される** | 選択したGPUとデータセットを確認します。先に進む前に、最初に報告された不一致の内容を読みます。 |
| **残高に未確認のNEBが表示される** | Suprnovaは、ブロックの承認回数が1回に達した時点で報酬を計上し、101回に達すると支払い可能にします。 |
| **支払い可能残高が0.01 NEBに達する** | デフォルト設定では、UTC基準で1時間ごとに実行される次回の一括支払いを確認します。ネットワーク手数料は受取人で分担します。 |

Suprnovaは、**プール手数料を1%**、Suprminerの **NEB開発者手数料を0%** と案内しています。初期のブロック補助金期間には、コンセンサスルールに従い、ブロックごとに新規発行される20 NEBのうち19 NEBがマイナーまたはプールに渡り、残りの1 NEBがプロジェクトに渡ります。ブロックに含まれる取引の手数料はSuprnovaが受け取ります。[プール手数料、報酬の確定と支払い条件](https://neb.suprnova.cc/)

## マイニングを続けるか判断する

フォアグラウンドでの試験運転は **Ctrl+C** で停止します。観測時刻、開始時と終了時の残高、支払われた報酬、消費電力量を記録します。コンセントで電力を測ると、ファンの消費電力と電源ユニットの変換損失も計測に含まれます。1日あたりの利益が小さいほど、これらの費用が収益性に大きく影響します。具体的な計算例は [RTX 3070を3枚使ったNEBとPearlの収益性比較](/articles/neb-vs-pearl-rtx-3070-mining-profitability/) を参照してください。KeplerとTESSの背景は、[NEBの学習証明が生成するもの](/articles/neb-blockchain-proof-of-training/)を参照してください。
