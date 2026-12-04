---
title: "Microsoft 365で雇用主に見える情報：Teams、ファイル、Copilot"
date: 2026-12-03
lastmod: 2026-12-03
toc: true
draft: false
description: "Microsoft 365でTeamsの出席、業務ファイル、削除済みチャット、Copilotのプロンプトを誰が確認できるか、管理対象デバイスで何が変わるかを説明します。"
genre: ["プライバシー", "サイバーセキュリティ"]
tags: ["Microsoft 365", "従業員の監視", "Microsoft Teams", "Microsoft Purview", "Viva Insights", "Microsoft Copilot"]
cover: "/img/cover/microsoft-365-employee-monitoring.webp"
coverAlt: "アクティビティ、会議、ドキュメントの各パネルを表示するノートパソコンの編集用イラスト"
coverCaption: ""
---

雇用主は、**Microsoft 365の業務アカウントでの操作やコンテンツ**を確認する方法をいくつも持っています。Teams会議の開催者は、あなたが参加した時刻を確認できる場合があります。レポート作成ロールを割り当てられた人はメッセージ数を確認でき、必要な権限を持つコンプライアンス調査担当者は、保持ポリシーに従って保存されたメッセージを取得できる場合があります。それぞれ目的が異なり、**アクセスできる人、適用される設定、現在も残っているデータ**によって確認できる内容が変わります。[Microsoft 365の利用状況レポート](https://learn.microsoft.com/en-us/microsoft-365/admin/activity-reports/activity-reports) · [Teamsの出席レポートポリシー](https://learn.microsoft.com/en-us/microsoftteams/teams-analytics-and-reports/meeting-attendance-report) · [Microsoft Purview eDiscovery](https://learn.microsoft.com/en-us/purview/edisc)

## Microsoft 365では誰が何を確認できる？

まず、**確認する人の役割と、知ろうとしている内容**を考えます。会議を開催したマネージャーは開催者の役割で会議情報にアクセスできます。同じマネージャーが個人名付きの利用レポートを表示したり、保持対象のコンテンツを検索したりするには、別の権限が必要です。

| Microsoft 365の機能 | 通常アクセスできる人 | 表示される情報 |
|---|---|---|
| **Adoption Score** (導入状況スコア) | 対象となる管理者および閲覧者ロール | 組織全体の利用状況と、任意のグループ集計 |
| **利用状況レポート** | 割り当てられたレポートロールおよび対象管理者ロール | アクティビティ数と最終活動日。既定では名前を非表示 |
| **Teamsの出席情報** | 会議の開催者および対象となる共同開催者 | ポリシーで許可される範囲の出席者と時刻 |
| **Viva Insights** | 有効化されたマネージャーやリーダー | プライバシーのしきい値を適用した、集計済みの共同作業パターン |
| **Purview Audit** | 権限を持つ監査ユーザー | 対応イベントの記録 |
| **Purview eDiscovery** | 権限を持つ調査担当者 | 調査対象範囲内で検索できるコンテンツ |

*特定の事案を調べる場合は、数値、時刻、検索結果から結論を出す前に、どの機能がその記録を作成したか確認してください。*

## Teamsのアクティビティと出席情報の読み方

### Adoption Scoreと個人別の利用状況レポート

**Adoption Score**は、組織によるMicrosoft 365の利用状況をまとめます。Microsoftは、部門や地域などのグループ単位のレポートも任意で提供しています。**Teams User Activityレポート**は別の利用状況レポートで、ユーザーごとのプライベートチャットのメッセージ、チャネルへの投稿と返信、通話、会議の数を示します。[Adoption Scoreの概要](https://learn.microsoft.com/en-us/microsoft-365/admin/adoption/adoption-score) · [Adoption Scoreのプライバシー設定](https://learn.microsoft.com/en-us/microsoft-365/admin/adoption/privacy) · [Teams User Activityレポート](https://learn.microsoft.com/en-us/microsoft-365/admin/activity-reports/microsoft-teams-user-activity-preview)

Microsoftは利用状況レポートの**ユーザー、グループ、サイトの識別情報**を既定で非表示にします。グローバル管理者は設定を変更できます。**Usage Summary Reports Reader**ロールでも、ユーザーの詳細を含まない概要が表示されます。Microsoftによると、レポートは通常24～72時間以内に利用可能になります。[利用状況レポートのロールとプライバシー設定](https://learn.microsoft.com/en-us/microsoft-365/admin/activity-reports/activity-reports)

Teamsレポートの**音声時間**には注意が必要です。Microsoftはこの項目を、ユーザーが音声を送受信した通話や会議への参加時間と定義しています。45分という記録だけでは、その人が話した時間はほとんど分かりません。[Teamsの指標の定義](https://learn.microsoft.com/en-us/microsoft-365/admin/activity-reports/microsoft-teams-user-activity-preview)

### 会議の出席状況と通話品質

**出席レポート**は個々の会議について作成されます。Teams管理者は、レポートをオフ、常にオン、または開催者に任せる設定を選びます。レポートを利用できる場合、開催者と対象となる共同開催者がアクセスできます。[会議出席ポリシー](https://learn.microsoft.com/en-us/microsoftteams/teams-analytics-and-reports/meeting-attendance-report) · [開催者と共同開催者のアクセス](https://support.microsoft.com/en-us/teams/meetings/manage-meeting-attendance-reports-in-microsoft-teams)

別々の2つのポリシー設定で、**参加者をレポートに含めるか**と**参加者の詳細を含めるか**を制御します。参加者は、ポリシーで選択が許されている場合、**Identify me in attendance reports**を使ってレポートに表示するか選べます。詳細設定では、参加時刻、退出時刻、滞在時間を記載するか、出席者だけを記載するかを選びます。[出席ポリシーのオプション](https://learn.microsoft.com/en-us/microsoftteams/teams-analytics-and-reports/meeting-attendance-report)

通話が途切れる場合、サポートチームは**Call Quality Dashboard**で全体的な品質の傾向を調べ、**Call Analytics**で個別の通話や会議を診断します。アクセスできるかどうかはTeamsのロールによって異なります。これらのツールは接続不良の調査に役立ちます。会議に誰が参加したかを示すのは出席レポートです。[Call Quality Dashboardの設定とロール](https://learn.microsoft.com/en-us/microsoftteams/turning-on-and-using-call-quality-dashboard) · [Teams Call Analytics](https://learn.microsoft.com/en-us/microsoftteams/use-call-analytics-to-troubleshoot-poor-call-quality)

**例：**架空のプロジェクト会議のレポートに、参加者が10:04に参加し、10:26に退出したと記録されているとします。この行が示すのは、表示されたセッションでの**22分間の接続時間**です。フォローアップ作業を引き受けた人を確認するには、会議メモやタスク記録を調べます。出席レポートは別の質問に答えるものです。

### Viva Insightsでマネージャーに見える情報

**Viva Insights**は、有効化されたマネージャーやリーダーに、会議時間などの集計済みの共同作業パターンを表示します。Microsoftは、マネージャーが利用対象になるかを判断する**チームの最小人数**と、対象ビューでしきい値を下回るグループの結果を抑制する**グループの最小人数**を区別しています。これらの設定では5人が最小値として文書化されており、より高いしきい値も指定できます。マネージャーのアクセス権は構成にも左右されます。[Viva Insightsのマネージャー設定](https://learn.microsoft.com/en-us/viva/insights/advanced/setup-maint/manager-settings) · [Viva Insightsのプライバシー保護](https://learn.microsoft.com/en-us/viva/insights/advanced/privacy/privacy)

**例**：組織がグループの最小人数を8人に設定し、1週間にOutlookとTeamsを使った人がグループ内で6人だけだった場合、そのしきい値を使うビューではVivaが組織向けの分析結果を表示しません。より大きなアクティブグループの集計結果は、定例会議について話し合うきっかけになります。個人の貢献は、**仕事の成果と従業員との対話**をもとに評価してください。

## ファイルや削除したメッセージはどうなる？

### 監査記録と検索できるコンテンツ

**Microsoft Purview Audit**は、対応している操作を記録します。たとえば、監査権限を持つ調査担当者はSharePointからのダウンロードを検索し、記録された操作、ユーザー、時刻、項目を確認できます。**eDiscovery**は、対応する場所にあるメッセージやドキュメントなどを検索します。アクセス権は割り当てられた権限と案件の範囲によって異なります。[監査アクティビティ](https://learn.microsoft.com/en-us/purview/audit-log-activities#file-and-page-activities) · [監査記録のプロパティ](https://learn.microsoft.com/en-us/purview/audit-log-detailed-properties) · [eDiscoveryの権限](https://learn.microsoft.com/en-us/purview/edisc-permissions)

**Audit (Standard)** の既定の保存期間は180日です。**Audit (Premium)** では、対象ユーザーのExchange Online、SharePoint、OneDrive、Microsoft Entraの監査記録は既定で1年間保存されます。その他のアクティビティは通常、既定で180日間保存されます。該当する場合は、カスタム監査保持ポリシーが優先されます。[Purview監査保持ポリシー](https://learn.microsoft.com/en-us/purview/audit-log-retention-policies)

これらの期間は**イベントの記録**に適用されます。元のドキュメントやチャットには、それぞれ別の保持ルールがあります。

{{< figure src="purview-audit-retention-comparison.webp" alt="Audit Standardの既定の180日と、Premiumで対象となるワークロードの既定の1年間を比較した棒グラフ" caption="適用される監査記録の保持期間は、ワークロード、ユーザーライセンス、カスタムポリシーによって決まります" >}}

### SharePointのバージョンと退職した従業員のOneDrive

**バージョン履歴**は、SharePointとOneDriveのバージョン数の制限内で、ファイルの以前の状態を保存します。「変更前にファイルに何が書かれていたか」という問いに役立ちます。**監査ログ**は「このファイルに対して、どのアカウントが対応する操作を実行したか」という問いに役立ちます。ファイル自体へのアクセスは共有権限と管理手順に従います。[SharePointとOneDriveのバージョン履歴の制限](https://learn.microsoft.com/en-us/sharepoint/document-library-version-history-limits)

従業員が退職した場合、アカウント削除後に**OneDriveの委任**によってマネージャーがアクセスできることがあります。Microsoftの資料では、設定されている場合、既定で指定されたマネージャーに自動的に委任され、別の所有者も指定できます。アカウント削除後のOneDriveの既定の保持期間は30日で、変更できます。[OneDriveの保持と削除](https://learn.microsoft.com/en-us/sharepoint/retention-and-deletion)

### 削除したTeamsチャット

メッセージを削除すると、Teams上で表示されるコピーが消えます。**保持ポリシーやeDiscoveryの保全措置**によってコンプライアンス用のコピーが保持され、権限を持つ調査担当者が検索できる場合があります。コピーが残る期間は、適用されるポリシーや保全措置によって異なります。Teamsで共有したファイルには、SharePointまたはOneDriveで別のライフサイクルが適用されます。[Teamsの保持ポリシー](https://learn.microsoft.com/en-us/purview/retention-policies-teams) · [eDiscoveryでTeamsコンテンツを検索する](https://learn.microsoft.com/en-us/purview/edisc-search-teams)

{{< figure src="teams-message-deletion-and-hold.webp" alt="削除されたTeamsメッセージがチャット表示から消える一方、保全措置によって検索可能なコンプライアンス用コピーが残ることを示す図" >}}

## Microsoft 365 Copilotのプロンプトを見られるのは誰？

**Microsoft 365 Copilot**は、サインインしたユーザーが組織内のコンテンツに持つアクセス権に従います。たとえば、SharePointのポリシー案が組織内の全員にすでに共有されていれば、アクセス権のあるユーザーにCopilotがその案を表示する場合があります。予想外の結果を調べるときは、**そのファイルを開く権限を誰が持つか**確認してください。[Microsoft Copilotのデータプライバシーとアクセス権](https://learn.microsoft.com/en-us/copilot/microsoft-365/microsoft-365-copilot-privacy)

**Copilotのやり取りの記録**には別のルールが適用されます。監査記録は操作とアクセスしたリソースを示します。Microsoftによると、プロンプトと応答のテキストは、ユーザーのExchangeメールボックス内の非表示フォルダーに保存されます。権限を持つ調査担当者はeDiscoveryを通じて対象コンテンツを検索できます。**保持ポリシー**は、対象となるやり取りの保存と削除を管理します。[Copilotの監査アーキテクチャ](https://learn.microsoft.com/en-us/copilot/plan/architecture-data-protection-auditing) · [eDiscovery内のCopilotデータ](https://learn.microsoft.com/en-us/purview/edisc-search-copilot-data) · [Copilotの保持ポリシー](https://learn.microsoft.com/en-us/purview/retention-policies-copilot)

## 個人のノートパソコンで雇用主に見える情報は変わる？

個人所有の端末でも、サインインしてTeams、OneDrive、その他の業務サービスを使えば、**業務アカウント上のアクティビティ**が記録されます。Microsoft Entraのサインインログには、ユーザー、アプリケーション、サインインの状態など認証情報が含まれます。[Microsoft Entraのサインインログ](https://learn.microsoft.com/en-us/entra/identity/monitoring-health/concept-sign-ins)

**Intuneへの登録**により、モデルやシリアル番号などの端末識別情報が権限のあるスタッフに表示されます。Microsoftによると、個人の閲覧履歴は登録によって見える情報に含まれません。これは登録による可視性だけを説明しています。個人端末の職場ポリシーについては、[BYODポリシーのガイド](/articles/the-challenges-and-opportunities-of-implementing-a-byod-policy/)を参照してください。[Intune登録時に見える情報](https://learn.microsoft.com/en-us/intune/intune-service/user-help/what-info-can-your-company-see-when-you-enroll-your-device-in-intune)

**Microsoft Defender for Endpoint**が適用された端末では、必要な権限を持つセキュリティ分析担当者がネットワーク接続イベントを確認できる場合があります。公開されている`DeviceNetworkEvents`テーブルには、リモートURLまたはドメインのフィールドがあります。接続記録はアプリケーションやバックグラウンドプロセスによって発生した可能性があります。人の閲覧行動と解釈する前に、接続を開始したプロセスを確認してください。[Defenderのネットワークイベントフィールド](https://learn.microsoft.com/en-us/defender-xdr/advanced-hunting-devicenetworkevents-table) · [Defender Advanced Huntingへのアクセス](https://learn.microsoft.com/en-us/defender-xdr/advanced-hunting-overview)

{{< youtube id="JAN-NApZlCA" title="Microsoft Teamsはあなたを見ている | 見られる情報" enable="true" >}}

## ITや人事に確認すること

1. **職場のプライバシー通知を確認します**。どのMicrosoft 365サービスや端末ツールがデータを収集するか、組織が何に利用するか、個人名付きの記録を誰が見られるかを尋ねます。
2. **具体的な操作について確認します**。Teams会議なら出席ポリシーと開催者のアクセス権を調べます。削除したチャットやCopilotとのやり取りなら、保持や保全措置について尋ねます。
3. **端末登録は別に確認します**。Intuneに登録されている場合、**Company Portal → Device Details**を開き、組織が端末をどう分類しているか確認します。適用されるセキュリティツールや業務プロファイルもITに尋ねます。
4. **マネージャーは意思決定から始めます**。問題の判断に必要な範囲で、最も詳細度の低いビューを使います。個人名付きの出席記録を求める前に、定例会議がチームの時間を予想以上に使っていないか確認します。

英国の職場について、**Information Commissioner’s Office**は従業員監視の指針で、法的根拠、透明性、必要性、比例性を説明しています。Microsoftも、Office 365の導入や利用方法を評価する組織向けに、**データ保護影響評価の指針**を提供しています。まずは自分の職場に適用される規則や通知を確認してください。[従業員監視に関するICOの指針](https://ico.org.uk/for-organisations/uk-gdpr-guidance-and-resources/employment/monitoring-workers/data-protection-and-monitoring-workers/) · [Office 365のデータ管理者向けMicrosoftガイダンス](https://learn.microsoft.com/en-us/compliance/regulatory/gdpr-dpia-office365)

Microsoft 365が何かを記録していると言われたら、**レポートやポリシーの名前を尋ねてください**。回答から、どのロールがアクセスでき、記録が何を測り、元のコンテンツがまだ保管されているかが分かります。

## 参考資料

- [Microsoft 365レポートと識別情報のプライバシー設定](https://learn.microsoft.com/en-us/microsoft-365/admin/activity-reports/activity-reports)
- [Microsoft Teamsの出席とエンゲージメントのポリシー](https://learn.microsoft.com/en-us/microsoftteams/teams-analytics-and-reports/meeting-attendance-report)
- [Microsoft Viva Insightsのプライバシー保護](https://learn.microsoft.com/en-us/viva/insights/advanced/privacy/privacy)
- [Microsoft Purview Audit](https://learn.microsoft.com/en-us/purview/audit-solutions-overview)および[Microsoft Purview eDiscovery](https://learn.microsoft.com/en-us/purview/edisc)
- [Microsoft Copilotのデータ、プライバシー、セキュリティ](https://learn.microsoft.com/en-us/copilot/microsoft-365/microsoft-365-copilot-privacy)
- [データ保護と従業員の監視、英国Information Commissioner’s Office](https://ico.org.uk/for-organisations/uk-gdpr-guidance-and-resources/employment/monitoring-workers/data-protection-and-monitoring-workers/)
- [Microsoft Teamsはあなたを見ている | 見られる情報、The Future Workplace](https://www.youtube.com/watch?v=JAN-NApZlCA)
