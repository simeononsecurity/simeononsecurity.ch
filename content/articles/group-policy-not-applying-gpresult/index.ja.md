---
title: "グループ ポリシーが適用されないときに GPResult で原因を調べる"
date: 2026-12-29
lastmod: 2026-12-29
toc: true
draft: false
description: "GPResult を使い、グループ ポリシーが適用されない原因を調べます。リンク漏れ、セキュリティによる適用拒否、別の GPO による設定の上書きを見分けます。"
genre: ["Windows 管理", "システムのトラブルシューティング"]
tags: ["グループ ポリシー", "GPResult", "Active Directory", "GPO の優先順位"]
cover: "/img/cover/group-policy-gpresult-diagnostics.webp"
coverAlt: "ワークステーションの横で、重なったレポート用紙に虫眼鏡をかざしたイラスト"
coverCaption: ""
---

Active Directory でコンピューターのポリシーを設定したのに、ワークステーションでは古い設定のままです。なぜグループ ポリシーが適用されないのでしょうか。問題のあるコンピューターで GPResult を実行し、次の順に確認します。**GPO は適用範囲に入っているか。コンピューターはセキュリティ フィルターを通過したか。その設定にはどの GPO が優先されたか。**

この演習では 6 本の HTML レポートを作成し、各変更とその結果を対応づけた診断記録を残します。リンクと継承の仕組みを確認するには、[グループ ポリシー オブジェクトの解説](/articles/what-are-gpos-group-policy-objects/)を参照してください。

<!--more-->

## テスト用 OU を用意してレポートを取得する

運用環境とは別の Active Directory ドメインで、`GPResult-Lab` という組織単位を 1 つと、ドメインに参加した `LAB-PC01` という Windows 11 Pro または Enterprise x64 ワークステーションを 1 台用意します。**コンピューター アカウント**をテスト用 OU の直下に配置します。演習用 GPO とそのリンクを管理する権限のあるアカウントを使い、クライアントのローカル管理者権限も確保します。

グループ ポリシーの管理コンソール（GPMC）で、リンクを設定せずに `LAB-GP-Target` と `LAB-GP-Override` の 2 つの GPO を作成します。どちらも **コンピューターの構成 > ポリシー > 管理用テンプレート > システム > 非常に詳細なステータス メッセージを表示する** を編集します。対象側は **有効**、上書き側は **無効** に設定します。両方の GPO でコンピューターの構成自体は有効のままにし、既定のセキュリティ フィルターを維持して、WMI フィルターは追加しません。作業前に、テスト用 OU のグループ ポリシーの継承を調べ、競合する GPO がないか確認します。Microsoft の文書に[詳細な状態メッセージの設定](https://learn.microsoft.com/en-us/windows/client-management/mdm/policy-csp-admx-logon#verbosestatus)の説明があります。

`LAB-PC01` で **コマンド プロンプト**を管理者として起動し、次のコマンドを実行します。演習を実行するたびに、新しいローカル フォルダーを使います。コンピューター ポリシーの処理が正常に完了してからレポートを保存します。 コマンドは1行ずつ実行します。フォルダーの作成や移動、またはポリシーの更新に失敗した場合は中止します。

```cmd
set "GPRESULT_RUN=%USERPROFILE%\GPResult-Lab-%RANDOM%-%RANDOM%"
mkdir "%GPRESULT_RUN%" && cd /d "%GPRESULT_RUN%"
gpupdate /target:computer /force
gpresult /scope computer /h 01-scope-before.html
```

HTML を開き、コンピューター名、前回のポリシー処理時刻、ドメイン コントローラーを確認します。コンピューターの結果で GPO 名を検索し、次に目的のポリシー設定と、その設定で **優先された GPO** を探します。GPResult は前回処理されたポリシーの結果セット（RSoP）を読み取ります。GPUpdate はポリシーの再処理を要求します。Microsoft の [GPResult](https://learn.microsoft.com/en-us/windows-server/administration/windows-commands/gpresult) と [GPUpdate](https://learn.microsoft.com/en-us/windows-server/administration/windows-commands/gpupdate) のコマンド リファレンスを参照してください。

## 変更前後のレポートを 3 組比較する

以下は期待される結果を示す**レポートの抜粋例**です。Windows で自分の HTML レポートを生成し、診断記録には実際のレポートの文言をそのまま記載します。

### 1. GPO が適用範囲外にある

どちらの GPO もリンクしていない状態では、`01-scope-before.html` の「適用済み」と「拒否」のどちらの一覧にも `LAB-GP-Target` は表示されないはずです。GPMC で `GPResult-Lab`、適用範囲に関係する親コンテナー、サイトのいずれにも対象 GPO のリンクがないことを確認します。対象 GPO をテスト用 OU にリンクします。上書き側にはリンクを設定しません。

```cmd
gpupdate /target:computer /force
gpresult /scope computer /h 01-scope-after.html
```

| レポート | 期待される表示の抜粋 |
|--------|------------------|
| **変更前** | `LAB-GP-Target` は表示されない |
| **変更後** | `LAB-GP-Target` が適用される。対象 GPO が優先され、設定は **有効** になる。 |

### 2. セキュリティ フィルターで GPO が拒否される

対象 GPO のリンクを維持します。対象 GPO の **委任 > 詳細設定** を開き、**認証されたユーザー**（Authenticated Users）の **読み取り** は許可したまま、**グループ ポリシーの適用** の **許可** のチェックを外します。拒否欄はオフのままにし、演習用コンピューターに別経路から適用権限が付与されていないことを確認します。ポリシーを更新し、変更前のレポートを保存します。

```cmd
gpupdate /target:computer /force
gpresult /scope computer /h 02-security-before.html
```

対象 GPO の **スコープ > セキュリティ フィルター** で `LAB-PC01` をコンピューター オブジェクトとして追加します。このコンピューターに **読み取り** と **グループ ポリシーの適用** の両方の権限が付いたことを確認します。ポリシーを更新し、変更後のレポートを保存します。 対象のコンピューターが表示されない場合は、選択画面で **オブジェクトの種類 > コンピューター** を選びます。

```cmd
gpupdate /target:computer /force
gpresult /scope computer /h 02-security-after.html
```

| レポート | 期待される表示の抜粋 |
|--------|------------------|
| **変更前** | `LAB-GP-Target` はセキュリティ フィルターにより拒否された一覧に載る |
| **変更後** | `LAB-GP-Target` が適用される。対象 GPO が優先され、設定は **有効** になる。 |

### 3. 別の GPO が設定に優先される

対象 GPO の適用に必要な権限を維持します。`LAB-GP-Override` を同じ OU にリンクし、**リンク順序を 1** に設定します。同じ OU 内では通常、リンク順序の数字が最も小さい GPO が優先されます。Microsoft の[グループ ポリシーの処理規則](https://learn.microsoft.com/en-us/windows-server/identity/ad-ds/manage/group-policy/group-policy-processing)を参照してください。

```cmd
gpupdate /target:computer /force
gpresult /scope computer /h 03-precedence-before.html
```

OU の **リンクされたグループ ポリシー オブジェクト** タブで `LAB-GP-Target` をリンク順序 1 に移動します。両方のリンクを有効のままにします。ポリシーを更新し、変更後のレポートを保存します。

```cmd
gpupdate /target:computer /force
gpresult /scope computer /h 03-precedence-after.html
```

| レポート | 期待される表示の抜粋 |
|--------|------------------|
| **変更前** | 両方の GPO が適用される。上書き側が優先され、設定は **無効** になる。 |
| **変更後** | 両方の GPO が適用される。対象側が優先され、設定は **有効** になる。 |

## 診断記録を保存し、演習環境を元に戻す

次の記入例をひな形にします。各レポートの組をチケットまたは承認済みの証跡保管先に添付します。**各レポートの処理時刻とドメイン コントローラー**も記載します。HTML にはコンピューター、アカウント、グループ、ポリシー設定が記録されるため、アクセスを制限します。

| 記録項目 | 演習での記入例 |
|--------------|-------------|
| **対象** | `LAB-PC01`、コンピューターのスコープ、OU は `GPResult-Lab` |
| **期待する設定** | 非常に詳細なステータス メッセージを表示する、**有効** |
| **適用範囲** | `01-scope-before.html` / `01-scope-after.html`。OU にリンクを追加したところ、対象 GPO が結果に表示され、適用された。 |
| **セキュリティ** | `02-security-before.html` / `02-security-after.html`。テスト用コンピューターに読み取りと適用の権限を付与したところ、拒否が解消した。 |
| **優先順位** | `03-precedence-before.html` / `03-precedence-after.html`。対象 GPO をリンク順序 1 に移動したところ、優先される GPO が上書き側から対象側に変わった。 |

HTML ファイルごとに次の項目をチケットに転記します。

```text
レポートファイル：
保存時刻とタイムゾーン：
コンピューターポリシーの最終処理時刻：
ドメインコントローラー：
GPO の状態または拒否理由：
優先された GPO と設定値：
```

レポートが古い状態のままか更新に失敗する場合は、**イベント ビューアー > アプリケーションとサービス ログ > Microsoft > Windows > GroupPolicy > Operational（運用）** を開きます。**ActivityID** で失敗した処理を特定し、記録されたエラーと、ポリシーを処理したドメイン コントローラーを確認します。変更後は、ドメイン レプリケーションを通じて新しい GPO とリンクの状態がクライアントに反映されていることを確認してから、次の変更を行います。ユーザー側の問題では、対象ユーザーのセッションで `gpresult /scope user /h user.html` を実行して結果を取得します。イベントを突き合わせる方法は Microsoft の[グループ ポリシーのトラブルシューティング ガイド](https://learn.microsoft.com/en-us/troubleshoot/windows-server/group-policy/applying-group-policy-troubleshooting-guidance)を参照してください。

演習が終わったら、演習用の 2 本のリンクだけを削除し、コンピューター ポリシーを更新して、復旧確認用のレポートを取得します。両方の演習用 GPO が表示されないことを確認し、設定を最初の状態と比較します。次の管理者が変更内容と理由を追えるよう、判断ごとに変更前と変更後のレポートを一組ずつ保管します。
