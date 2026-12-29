---
title: "GNU ddrescueで故障しかけたUSBドライブからファイルを復旧する"
date: 2026-12-29
lastmod: 2026-12-29
toc: true
draft: false
description: "Linuxで故障しかけたUSBドライブからファイルを復旧します。GNU ddrescueのイメージ作成をマップファイルで再開し、復旧したファイルを検証します。"
genre: ["データ復旧","Linux"]
tags: ["GNU ddrescue","USBファイル復旧","ディスクイメージ作成","PhotoRec"]
cover: "/img/cover/recover-failing-usb-drive-ddrescue.webp"
coverAlt: "携帯型ドライブの横にUSBメモリーがあり、その間に青い光の筋が走っている。"
coverCaption: ""
---

Linuxで想定どおりの容量が表示されているのに、USBドライブで読み取りエラーが発生しますか？ 接続が維持されている場合は、**GNU ddrescueでドライブ全体のイメージを作成します**。ディスクイメージ（デバイス全体のコピー）とマップファイル（イメージ作成の進捗記録）を、別の物理ドライブに保存します。

マップファイルを使ってイメージの作成を再開し、イメージからファイルを復旧します。ファイルの消失を許容できない場合は、作業を中止して専門のデータ復旧業者に相談してください。

以下の練習では、内容が分かっている2つのファイルを含む16 MiBのイメージを使います。先頭の1 MiBをコピーし、同じマップファイルで再開して、復旧したファイルを元のSHA-256チェックサムで検証します。

## 作業を中止すべきか判断する

バックアップがなく、ファイルの消失を許容できない場合は、**作業を中止して専門のデータ復旧業者に相談してください**。コネクターが破損している、ドライブが異常に熱くなる、Linuxが誤った容量を表示する、接続が繰り返し切れる場合も同様です。イメージ作成が停止してからドライブを取り外します。抜き差しや修復の試行を繰り返さないでください。

イメージ作成の初回パスを試すのは、USBドライブの接続が維持され、想定どおりの容量が表示され、データ消失のリスクを受け入れられる場合です。コピー元はアンマウントしたままにします。故障しかけたドライブをフォーマットしたり、ファイルシステムを修復したり、データを書き込んだりしないでください。[GNU ddrescueの安全上の注意](https://www.gnu.org/software/ddrescue/manual/ddrescue_manual.html#Important-advice)を参照してください。

## 使い捨てのイメージで練習する

管理者権限を使えるDebianまたはUbuntuの端末で、練習用のツールをインストールします。パッケージ名は `gddrescue`、イメージ作成コマンドは `ddrescue` です。

```bash
sudo apt install gddrescue dosfstools mtools
```

### コピー元を作成してチェックサムを記録する

練習には新しいシェルを使います。一時ディレクトリを作成した後のコマンドは、すべて一般ユーザー権限で実行し、通常のファイルだけを扱います。FATファイルシステムはイメージの先頭から始まるので、パーティションテーブルもマウントも不要です。

```bash
lab=$(mktemp -d) && cd "$lab" || exit 1
mkdir originals recovered
printf '123,456\n' > originals/REPORT.TXT
head -c 2097152 /dev/zero | LC_ALL=C tr '\000' 'A' > originals/SAMPLE.BIN
(cd originals && sha256sum REPORT.TXT SAMPLE.BIN) > SHA256SUMS

truncate -s 16M source.img
mkfs.fat source.img
mcopy -i source.img originals/REPORT.TXT originals/SAMPLE.BIN ::
```

### 先頭の1 MiBをコピーしてから再開する

最初のコマンドではコピーを **1 MiB** に制限します。正常なテストデータの決まった位置で処理を止めるためです。この練習では読み取りエラーを発生させません。

```bash
ddrescue --no-scrape --size=1MiB source.img rescue.img rescue.map
ddrescuelog --show-status rescue.map
wc -c < rescue.img
```

イメージは1,048,576バイトになります。マップファイルにはddrescueがコピーした範囲が記録されます。**入力、出力、マップファイルを変えずに**、サイズ制限だけを外します。ddrescueはコピー済みの範囲を飛ばし、残りをコピーします。[GNU ddrescueのマニュアル](https://www.gnu.org/software/ddrescue/manual/ddrescue_manual.html#Algorithm)を参照してください。

```bash
ddrescue --no-scrape source.img rescue.img rescue.map
ddrescuelog --show-status rescue.map
wc -c < rescue.img
cmp source.img rescue.img
```

両方のイメージが一致すれば、サイズは16,777,216バイトになり、`cmp` は何も出力しません。実際のドライブでは読み取れない範囲が残ることがあります。完全なイメージでは、マップの `rescued` の合計がコピー元のサイズと一致し、`non-tried`、`non-trimmed`、`non-scraped`、`bad-sector` がすべてゼロになります。コマンドが終了しただけでは、イメージの完全性を確認できません。

### 2つのファイルを取り出して検証する

`rescue.img` からファイルを読み出し、別の `recovered` ディレクトリに書き込みます。そのディレクトリで、元のファイルから作ったチェックサム一覧と照合します。

```bash
mcopy -i rescue.img ::REPORT.TXT recovered/REPORT.TXT
mcopy -i rescue.img ::SAMPLE.BIN recovered/SAMPLE.BIN
(cd recovered && sha256sum -c ../SHA256SUMS)
```

英語の端末出力では、両方の行末に成功を示す `OK` が表示されます。チェックサムが一致しない場合やファイルが見つからない場合は検証失敗です。元のチェックサムがない実際の復旧では、正常なストレージ上で復旧ファイルを開くかテストします。ファイルが開くことだけでは、チェックサムの一致ほど確かな確認にはなりません。

## Linuxで故障しかけたドライブのイメージを作成する

### コピー元と保存先を確認する

接続方式、モデル、取得できる場合はシリアル番号、および容量を照合し、**USBデバイス全体**を特定します。イメージ作成には `/dev/sdb` などのディスク全体の項目を使います。ファイルマネージャーまたは `umount` でコピー元の全パーティションをアンマウントし、デバイス本体にも各パーティションにもマウントポイントが表示されないことを確認します。

```bash
lsblk -o NAME,SIZE,MODEL,SERIAL,TRAN,TYPE,MOUNTPOINTS
ls -l /dev/disk/by-id/
```

USBドライブの全容量分のイメージと復旧ファイルを格納できる**別の物理ドライブ**を用意します。その大きさのイメージを扱えるファイルシステムを選びます。`/mnt/healthy` を保存先の実際のマウントポイントに置き換えます。`findmnt` が表示するマウント元を `lsblk` のデバイスツリーと照合してください。

たとえば、`findmnt` に `/dev/sdc1` と表示された場合は、`lsblk` でこのパーティションが `/dev/sdc` の配下にあり、故障しかけたUSBドライブが `/dev/sdb` などの別のデバイスであることを確認します。保存先がマウントされていない場合や、別の物理ドライブにあると確認できない場合は中止します。

```bash
findmnt --mountpoint /mnt/healthy
df -h /mnt/healthy
```

`source` には `/dev/disk/by-id/` 配下で確認済みのデバイス全体へのリンクを指定します。パーティションを示す接尾辞は付けません。`recovery` は正常なドライブ上に設定します。USBデバイスごとに新しいディレクトリを作成します。作成に失敗した場合や、コピー元のリンクが正しいか分からない場合は、作業を止めてパスを確認します。

```bash
source=/dev/disk/by-id/REPLACE_WITH_VERIFIED_USB_ID
recovery=/mnt/healthy/usb-recovery
lsblk -o NAME,SIZE,MODEL,SERIAL,TRAN,TYPE,MOUNTPOINTS -- "$source"
mkdir -- "$recovery"
```

### 初回パスを実行する

確認プロンプトに応答する前に、引数の順序を確認します。最初がコピー元、次がイメージファイル、最後がマップファイルです。`--no-scrape` は細かく読み直すスクレイピング段階を飛ばすため、初回はddrescueが読み取りにくい範囲にかける処理を減らせます。

```bash
sudo ddrescue --ask --no-scrape "$source" "$recovery/usb.img" "$recovery/usb.map"
ddrescuelog --show-status "$recovery/usb.map"
```

中止するときは **Ctrl+C** を押し、ddrescueがマップファイルを保存して終了するまで待ちます。再開する前にデバイスの識別情報とマウント状態を再確認します。同じイメージとマップファイルを指定し、同じコマンドを実行します。復旧作業中も作業後も、この2つのファイルは一緒に保管します。[GNU ddrescueのオプション](https://www.gnu.org/software/ddrescue/manual/ddrescue_manual.html#Invoking-ddrescue)を参照してください。

### イメージから復旧する

復旧ツールでイメージ内のファイルシステムを読み取れるなら、元のファイル名とフォルダー構成を保ったままコピーしてみます。イメージを読み取り専用で開くツールを使ってください。ファイルシステムの修復を試す場合は、イメージのコピーを使います。

ファイルシステムを読み取れない場合は、イメージを **PhotoRec** で調べます。DebianまたはUbuntuでは、`testdisk` パッケージを入れると `photorec` コマンドを使えます。PhotoRecはファイル形式固有のシグネチャを探すため、通常は元のファイル名やディレクトリ構成を維持できません。

```bash
mkdir -- "$recovery/photorec-output"
photorec "$recovery/usb.img"
```

イメージ内の対象パーティションを選び、 **Search** （検索）を選択します。FAT、exFAT、NTFSの場合は **Other** （その他）を選びます。破損したファイルシステムで **Whole** （全体）が表示された場合は、選択したパーティション全体のスキャンに使います。

正常なドライブ上の `photorec-output` を指定します。PhotoRecは復旧ファイルを `recup_dir.*` フォルダーに保存します。各選択画面の操作は [PhotoRecの手順ガイド](https://www.cgsecurity.org/wiki/PhotoRec_Step_By_Step)に従ってください。

### 読み取れない範囲を再試行するか判断する

USBドライブを再度読み取る前に、復旧したファイルを確認します。重要なファイルが残っており、ドライブの状態が安定している場合は、コピー元の識別情報とマウント状態を確認してから再試行を1パスだけ実行します。このコマンドではスクレイピングも行えます。再試行回数を指定しても、所要時間に上限は付きません。

```bash
sudo ddrescue --ask --retry-passes=1 "$source" "$recovery/usb.img" "$recovery/usb.map"
ddrescuelog --show-status "$recovery/usb.map"
```

接続が切れる、発熱する、読み取り状態が悪化する場合は中止します。ddrescueでさらにデータを読み取れた場合は、新しい出力ディレクトリに取り出し、先に復旧したファイルを残します。未復旧のファイルが重要なら、専門のデータ復旧業者に相談します。

## 検証済みの復旧ファイルを保管する

検証した復旧ファイルを、別の正常な保存先にもコピーします。必要なファイルの確認が終わるまで、イメージとマップファイルは一緒に保管します。別のプラットフォームや復旧事例については、[データ復旧ツールのまとめ](/articles/best-data-recovery-tools-recover-lost-files/)を参照してください。
