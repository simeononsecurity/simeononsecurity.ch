---
title: "STIG スクリプトによる Windows Server STIG 準拠の自動化"
date: 2020-09-09
lastmod: 2026-12-23
description: "Windows Server 2012 R2、2016、2019 向けの過去の STIG 自動化と現行ベースラインの評価方法。"
---

## 過去の対象範囲

[スタンドアロン Windows Server 向け STIG スクリプト](https://github.com/simeononsecurity/Standalone-Windows-Server-STIG-Script) は、旧バージョンのスタンドアロンサーバーのセキュリティ設定を自動化するための参考資料です。README には次の OS ベースラインが記載されています。

- Windows Server 2012 R2: STIG V3R2
- Windows Server 2016: STIG V2R2
- Windows Server 2019: STIG V2R2

これらは過去のリビジョンであり、現行ベースラインでも Windows Server 2022 または 2025 との互換性を示す証拠でもありません。別の Windows 10/11 クライアント向け自動化をサーバーで使用しないでください。

## 現行の要件を評価する

セキュリティ技術実装ガイド（STIG）は、特定の製品とバージョンの構成要件を示します。自動化は反復作業を削減しますが、スクリプトの実行完了は準拠の証明にはなりません。サーバーの役割、ハードウェア、インストール済みアプリケーション、セキュリティポリシーに適用される設定を確認してください。

- [DoD の STIG カタログ](https://www.cyber.mil/stigs) で適用される最新の要件とリビジョンを確認します。
- [Microsoft のライフサイクルポリシー](https://learn.microsoft.com/en-us/lifecycle/) に照らして OS エディションとセキュリティ更新の提供状況を確認します。
- [Microsoft Security Compliance Toolkit](https://www.microsoft.com/en-us/download/details.aspx?id=55319) で設定を比較します。Microsoft のベースラインは、適用される STIG の代わりにはなりません。

## 構成を変更する前に

1. サーバー専用のソースコードとすべてのポリシー変更を確認します。ダウンロードしたスクリプトを直接実行しないでください。
2. 既存のポリシーとデータをバックアップし、復旧計画を作成します。
3. 本番環境に展開する前に、対象サーバーと同等の隔離された環境でテストします。
4. 承認された展開後、サービスの動作と個々の STIG チェックを検証します。例外と手動確認は別途記録します。

この過去のスクリプトは、最新の Windows Server 向けに検証されたインストールガイドではなく、準拠を保証するものでもありません。
