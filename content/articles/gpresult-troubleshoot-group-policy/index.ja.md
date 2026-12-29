---
title: "GPResult で Windows のグループポリシーが適用されない原因を調べる"
date: 2026-12-29
lastmod: 2026-12-29
toc: true
draft: false
description: "GPResult で適用されていない、または拒否された Windows の GPO を調べ、有効な設定を指定した GPO を特定します。"
genre: ["Windows の管理", "Active Directory"]
tags: ["GPResult", "グループポリシー", "トラブルシューティング"]
cover: "/img/cover/A_symbolic_art-style_image_illustrating_a_network_of_interc.webp"
coverAlt: "暗い背景にかみ合った歯車。"
coverCaption: ""
---

Windows の設定が対象のユーザーやコンピューターに適用されないのはなぜでしょうか。**GPResult** は、指定したアカウントやデバイスの**ポリシーの結果セット（RSoP）**を報告します。HTML レポートを使うと、グループポリシーオブジェクト（GPO）が見つからないのか、拒否されたのか、適用はされたものの別のポリシーの設定が優先されたのかを判断できます。

- **実行場所。** Active Directory ドメインに参加している、問題が発生した Windows 11 または Windows Server デバイスでコマンドプロンプトを使います。
- **事前に確認すること。** 適用されるはずの GPO と設定を把握しておきます。ユーザーポリシーは対象ユーザーのセッションで、コンピューターポリシーは管理者権限のコマンドプロンプトで確認します。
- **所要時間と難易度。** 最初のレポートを収集して読むまで約 5〜10 分です。レポートを読むためにドメインポリシーを変更する必要はありません。

## 問題が発生したコンピューターでレポートを生成する

ユーザーポリシーを確認するには、対象ユーザーのセッションで最初のコマンドを実行します。コンピューターポリシーを確認するには、同じデバイスで管理者権限のコマンドプロンプトを開き、2 番目のコマンドを実行します。

```bat
gpresult /scope user /h "%TEMP%\gp-user.html"
gpresult /scope computer /h "%TEMP%\gp-computer.html"
```

コマンドを実行したアカウントの一時フォルダーからファイルを開きます。すでにファイルがある場合は、別の名前を指定して前のレポートを残します。結果を比較する前に、レポートの対象ユーザーまたはコンピューターと、ポリシーが処理された時刻を確認します。同じ適用範囲の概要をテキストで表示するには、`gpresult /scope user /r` または `gpresult /scope computer /r` を使います。レポートのオプションとプラットフォームごとの詳細は、[GPResult コマンドリファレンス](https://learn.microsoft.com/en-us/windows-server/administration/windows-commands/gpresult)を参照してください。

Windows ARM64 では、同じ引数で `gpresult` の代わりに `"%SystemRoot%\SysWOW64\gpresult.exe"` を使います。[Windows Server Core](https://learn.microsoft.com/en-us/troubleshoot/windows-server/group-policy/agpm-gpresult-not-working) で `/h` が使えない場合は、`/r` の概要と下記のイベント ログを確認します。

## 結果を読み取り、次の確認項目を選ぶ

| レポートの表示 | 次に確認すること |
| --- | --- |
| 拒否またはフィルターで除外されたポリシーの一覧に GPO がある | 理由を読みます。セキュリティフィルター、WMI フィルター、該当する GPO の構成セクションが無効になっていないかを確認します。 |
| どちらの一覧にも GPO がない | アカウントが属する OU、有効なリンク、継承の状態、グループポリシーの処理イベントを確認します。 |
| GPO は適用されたが、設定が想定と異なる | レポートで該当する設定を探し、その設定を指定した GPO を確認します。グループポリシー管理コンソール（GPMC）で優先順位を比較します。 |

**例。** Ana が `PC-01` にサインインします。`Pilot-User` によって、スタートメニューから「ファイル名を指定して実行」が削除されるはずです。ユーザーレポートでは、`Pilot-User` がセキュリティフィルターで拒否されています。Ana が試験対象のグループに所属しているかを確認し、GPMC で GPO の**読み取り**と**グループポリシーの適用**のアクセス許可を確認します。承認を受けて修正した後、サインアウトして再度サインインし、新しいレポートを生成します。GPO が適用され、想定どおりの設定を指定していることを確認します。この例は、レポートに表示される結果の見方を示しています。

ユーザー ポリシーの場合は、GPO を取得するための [対象コンピューター アカウントの読み取り権限](https://learn.microsoft.com/en-us/troubleshoot/windows-server/group-policy/cannot-apply-user-gpo-when-computer-objects-dont-have-read-permissions) も確認します。

## GPResult で失敗の原因が分からない場合

問題が発生したコンピューターでイベントビューアーを開き、グループポリシーの**操作**ログを表示します。直近で失敗した処理の **ActivityID** を使って、対応するイベントを特定します。[Microsoft のグループポリシーのトラブルシューティング手順](https://learn.microsoft.com/en-us/troubleshoot/windows-server/group-policy/applying-group-policy-troubleshooting-guidance)に従い、それらのイベントを追跡します。レポートは組織内で管理してください。アカウント名、デバイス名、ポリシー設定が含まれる場合があります。

レポートが想定外のアカウントやリンクを示す場合は、適用範囲を変更する前に、[Windows の GPO がユーザーとコンピューターを対象にする仕組み](/articles/what-are-gpos-group-policy-objects/)を確認してください。
