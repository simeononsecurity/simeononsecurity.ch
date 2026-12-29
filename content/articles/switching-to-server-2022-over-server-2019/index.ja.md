---
title: "Windows Server 2019 と 2022 の比較：2025 を検討する条件"
date: 2023-02-08
lastmod: 2026-12-29
toc: true
draft: false
description: "Windows Server 2019 と 2022 の違いとサポート期限を確認し、ワークロードに合うアップグレードまたは移行方法を選びます。"
tags: ["Windows Server 2022", "アップグレード", "企業", "セキュリティ", "管理", "自動化", "パフォーマンス", "スケーラビリティ", "Windows Server 2019"]
cover: "/img/cover/An_image_of_a_server_room_with_rows_of_servers_running.webp"
coverAlt: "Windows Server 2022が動作するサーバーが並ぶサーバールームのイメージ。サーバーは整然と配置され、照明も明るく、よく整備された効率的なITインフラであることを示唆しているはずだ。"
coverCaption: ""
---

## はじめに

ワークロードごとに移行先を決めます。文書化した依存関係が移行を妨げる間は Windows Server 2019 を使い続けます。ベンダーが 2022 をサポートし、2025 を未認定なら 2022 を選びます。新規導入や対応を確認済みのワークロードでは、まず 2025 を評価します。

## 2019、2022、2025 の選び方

| 選択肢 | 適した条件 | Microsoft の延長サポート終了 |
| --- | --- | --- |
| [2019](https://learn.microsoft.com/en-us/lifecycle/products/windows-server-2019) を継続 | 必要なアプリやドライバーが移行を妨げる。更新を続けて移行日を決める。 | 2029 年 1 月 9 日 |
| [2022](https://learn.microsoft.com/en-us/lifecycle/products/windows-server-2022) へ移行 | ベンダーが 2022 をサポートし、2025 は未認定。 | 2031 年 10 月 14 日 |
| [2025](https://learn.microsoft.com/en-us/lifecycle/products/windows-server-2025) を評価 | ワークロード、ハードウェア、ベンダーが新バージョンに対応済み、または新規導入を計画中。 | 2034 年 11 月 14 日 |

[Microsoftが公開するWindows Serverのサービス提供日程](https://learn.microsoft.com/en-us/windows/release-health/windows-server-release-info#windows-server-major-versions-by-servicing-option)

## 強化されたセキュリティ機能

Windows Server 2022 ではプロトコル層で TLS 1.3 が既定で有効です。アプリ側の対応も必要です。セキュアコアの保護は対応するハードウェア、ファームウェア、ドライバー、設定に依存します。[Windows Server 2022 の新機能](https://learn.microsoft.com/en-us/windows-server/get-started/whats-new-in-windows-server-2022)を参照してください。

## 管理と自動化の改善

Windows Admin Center は Server 2019 も管理できます。Microsoft は Server 2022 向けにセキュアコア機能の状態確認と有効化の操作を追加しました。更新、バックアップ、復元の自動処理を移行先のバージョンで試します。

## パフォーマンスとスケーラビリティの向上

Microsoft によると Server 2022 の対応ハードウェアでのホスト上限はメモリ 48 TB、論理コア 2,048 個です。性能向上を見込む前に、実際のワークロードでスループットと遅延を測定します。

## 役割と配置ごとにアップグレードパスを確認する

クラスター外のサーバーでは、インストールメディアを使った 2019 から 2022 または 2025 への直接のインプレースアップグレードが可能です。[アップグレードの対応表](https://learn.microsoft.com/en-us/windows-server/get-started/install-upgrade-migrate)で役割、エディション、インストールの種類、言語を確認します。

フェールオーバークラスターのローリング OS アップグレードは、一度に一つのバージョンだけ進めます。2019、2022、2025 の順です。適用する手順は[役割と機能の対応表](https://learn.microsoft.com/en-us/windows-server/get-started/upgrade-migrate-roles-features)で確認します。 ローリングアップグレードは、クラスター化された Hyper-V やスケールアウトファイルサーバーなど、対象となるワークロードに限って実施します。Azure Local のフェールオーバークラスターには Lifecycle Manager を使います。

役割の対応表では、DNS サーバー、DHCP サーバー、Web サーバー（IIS）はインプレースアップグレードと移行の両方に対応しています。別のホストに役割を移す場合は移行を選びます。

Active Directory Domain Services について Microsoft は[新しいドメインコントローラーを追加し、旧コントローラーを降格する方法](https://learn.microsoft.com/en-us/windows-server/identity/ad-ds/deploy/upgrade-domain-controllers)を推奨します。Azure VM では [Azure VM のアップグレード手順](https://learn.microsoft.com/en-us/azure/virtual-machines/windows-in-place-upgrade)を読み、マネージドディスクの要件を確認します。

## 結論

対応済みのワークロードでは、まず 2025 を評価します。互換性上の制約があれば 2022 を選び、2019 の継続には期限を設けます。日程を決める前にパスを確認し、復元を試し、切り戻し条件を記録します。
