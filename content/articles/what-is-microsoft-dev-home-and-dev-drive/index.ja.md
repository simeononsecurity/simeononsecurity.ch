---
title: "Dev Home のサポート終了と Windows 11 での Dev Drive の設定"
date: 2023-06-15
lastmod: 2026-12-31
toc: true
draft: false
description: "Microsoft は 2025 年 5 月に Dev Home のサポートを終了しました。Windows 11 の設定で Dev Drive を作成する手順を紹介します。"
tags: ["デヴ・ホーム", "デブドライブ", "Windowsの開発", "開発ワークフロー", "カスタマイズ可能なウィジェット", "機械構成", "GitHubとの連携", "最適化された記憶装置", "Windowsデベロッパー", "合理的なワークフロー", "コード管理", "プロジェクトモニタリング", "ストレージ最適化", "開発ツール", "開発者生産性", "ウィンドウズ環境", "ReFSボリュームフォーマット", "パフォーマンス最適化", "ファイルシステムの性能", "GitHubリポジトリー", "ストレージソリューション", "ウィンドウズ11", "記憶管理", "効率的なコラボレーション", "開発資産", "生産性ツール", "Windows Dev Docs", "開発効率", "ワークフローの最適化", "Windowsの開発環境"]
cover: "/img/cover/A_cartoon_illustration_depicting_a_developer_working.webp"
coverAlt: "コンピューターで作業する開発者を描いたイラスト。"
coverCaption: ""
---

Microsoft は 2025 年 5 月に Dev Home のサポートを終了しました。Dev Drive は引き続き Windows 11 で利用できます。Dev Home をインストールしなくても、**Windows の設定**から作成できます。

{{< section-alias "dev-drivewindows開発者向けストレージの強化" "dev-driveの主な機能" >}}

## Windows 11 の設定で Dev Drive を作成する

Dev Drive は、開発作業向けに最適化された、回復性のあるファイル システム（ReFS）ベースのストレージ ボリュームです。Windows 11 ビルド 22621.2338 以降、ローカル管理者権限、および 50 GB 以上のディスク空き容量が必要です。Microsoft が示すメモリの最小要件は 8 GB で、推奨は 16 GB です。

1. **設定** > **システム** > **ストレージ** > **ストレージの詳細設定** > **ディスクとボリューム**を開きます。**開発ドライブの作成**を選びます。
2. パーティションのサイズを変更せずに仮想ハード ディスクを用意するには、**新しい VHD の作成**を選びます。名前を入力し、ユーザー プロファイル配下のフォルダーを選び、容量を 50 GB 以上に設定します。Microsoft は形式に **VHDX**、ディスクの種類に**動的に拡張する**を選ぶことを推奨しています。画面に表示される残りの案内に従ってボリュームを作成します。
3. エクスプローラーで **PC** を開き、新しいドライブが表示されることを確認します。ソース コードのリポジトリ、パッケージ キャッシュ、ビルドの出力先に使います。エディターなどのアプリは、元のドライブに置いたままにします。

物理パーティションを使う場合は、**既存のボリュームのサイズを変更する**を選んで空き領域を確保します。ディスク上の未割り当て領域を使うオプションが表示された場合は、そちらを選ぶこともできます。未割り当て領域は 50 GB 以上必要です。サイズを変更する前にファイルをバックアップしてください。新しいボリュームのラベル、ドライブ文字、サイズを設定します。Windows は、新しいボリュームをフォーマットするときに Dev Drive として指定します。Windows では既存のボリュームをそのまま Dev Drive に変換できません。ボリュームを再フォーマットすると、その内容は消去されます。

**開発ドライブの作成**が表示されない場合は、Windows の更新プログラムを確認し、PC を再起動します。職場が管理する PC では、ポリシーで Dev Drive の使用が許可されているか、管理者に確認してください。

{{< section-alias "dev-home-windows開発者向けコントロールセンター" "dev-homeの主な機能" >}}

## Dev Home でできたこと

Dev Home は、Windows 開発者向けのダッシュボードでした。ウィジェットには CPU、GPU、メモリ、ネットワーク、GitHub の動作状況が表示されていました。マシン構成ツールを使うと、アプリのインストール、リポジトリのクローン、WinGet 構成の適用、Dev Drive の作成ができました。[2023 年の公開時の動画](https://www.youtube.com/watch?v=bC-60KNgLuE)は、当時の Dev Home アプリを紹介しています。

{{< youtube id="bC-60KNgLuE" >}}

{{< section-alias "まとめ" "参考文献" >}}

## 参考資料

- [Microsoft Learn：Dev Home のアーカイブ ドキュメント](https://learn.microsoft.com/en-us/previous-versions/windows/dev-home/setup)
- [Microsoft Learn：Windows 11 で Dev Drive を設定する](https://learn.microsoft.com/en-us/windows/dev-drive/)
