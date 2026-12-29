---
title: "Windows Server 2019 と 2022 の比較：2025 を検討する条件"
date: 2023-02-08
lastmod: 2026-12-29
toc: true
draft: false
description: "Windows Server 2022 と Server 2019 を比較し、セキュリティ、管理、自動化、パフォーマンス、アップグレード計画を確認します。"
tags: ["Windows Server 2022", "アップグレード", "企業", "セキュリティ", "管理", "自動化", "パフォーマンス", "スケーラビリティ", "Windows Server 2019"]
cover: "/img/cover/An_image_of_a_server_room_with_rows_of_servers_running.webp"
coverAlt: "Windows Server 2022が動作するサーバーが並ぶサーバールームのイメージ。サーバーは整然と配置され、照明も明るく、よく整備された効率的なITインフラであることを示唆しているはずだ。"
coverCaption: ""
---
## はじめに

テクノロジーが進化するにつれて、ビジネスを実行するために使用するソフトウェアも進化しています。Microsoft Windows Server の複数のサポート対象版が業務を支えています。2019 と 2022 のセキュリティ、管理、容量の違いを確認し、2022 と 2025 のどちらを移行先にするか判断します。

## 2019、2022、2025 の選び方

| 選択肢 | 適した条件 | Microsoft の延長サポート終了 |
| --- | --- | --- |
| [2019](https://learn.microsoft.com/en-us/lifecycle/products/windows-server-2019) を継続 | 必要なアプリやドライバーが移行を妨げる。更新を続けて移行日を決める。 | 2029 年 1 月 9 日 |
| [2022](https://learn.microsoft.com/en-us/lifecycle/products/windows-server-2022) へ移行 | ベンダーが 2022 をサポートし、2025 は未認定。 | 2031 年 10 月 14 日 |
| [2025](https://learn.microsoft.com/en-us/lifecycle/products/windows-server-2025) を評価 | ワークロード、ハードウェア、ベンダーが新バージョンに対応済み、または新規導入を計画中。 | 2034 年 11 月 14 日 |

[Microsoftが公開するWindows Serverのサービス提供日程](https://learn.microsoft.com/en-us/windows/release-health/windows-server-release-info#windows-server-major-versions-by-servicing-option)

__________________________________________________________________________________

### 強化されたセキュリティ機能

Windows Server 2022 にアップグレードする主な理由の 1 つは、強化されたセキュリティ機能です。[シールドされた仮想マシン](https://learn.microsoft.com/en-us/windows-server/security/guarded-fabric-shielded-vm/guarded-fabric-and-shielded-vms)は Server 2019 ですでに利用できます。Server 2022 の Windows コンテナーは、ポータブル ID を使い、ドメインに参加していないホストでもグループ管理サービスアカウント（gMSA）で認証できます。

Windows Server 2022 ではプロトコル層で TLS 1.3 が既定で有効です。アプリ側の対応も必要です。セキュアコアの保護は対応するハードウェア、ファームウェア、ドライバー、設定に依存します。[Windows Server 2022 の新機能](https://learn.microsoft.com/en-us/windows-server/get-started/whats-new-in-windows-server-2022)を参照してください。

[Microsoft Defender for Endpoint](https://learn.microsoft.com/en-us/defender-endpoint/onboard-server)（旧 Defender ATP）は 2019 と 2022 の両方で脅威の検出と対応を提供します。対象のサーバーをサービスにオンボードします。

__________________________________________________________________________________

### 管理と自動化の改善

一元管理ツールの [Windows Admin Center](https://learn.microsoft.com/en-us/windows-server/manage/windows-admin-center/plan/installation-options) は Server 2019 も管理できます。このプラットフォームにより、管理者はサーバーの管理・監視や、仮想マシンの作成・展開などの一般的な作業を容易に行うことができます。Server 2022 ではセキュアコアの状態表示と対応機能の有効化も行えます。

どちらのバージョンでも更新やバックアップを自動化すると、手作業が減り、運用手順を統一できます。この自動化機能の向上により、手作業の必要性が減り、重要なタスクが一貫して効率的に実行されるようになるため、企業の時間とコストを削減することができます。移行先のバージョンで更新、バックアップ、復元を試します。

__________________________________________________________________________________

### パフォーマンスとスケーラビリティの向上

Microsoft によると Server 2022 の対応ハードウェアでのホスト上限はメモリ 48 TB、論理コア 2,048 個です。性能向上を見込む前に、実際のワークロードでスループットと遅延を測定します。

Hyper-V 上の第 2 世代 VM に割り当てられる仮想プロセッサは、Server 2019 で最大 240、2022 で最大 1,024 です。実行中の VM は両バージョンともホスト 1 台あたり最大 1,024 台です。構成を決める前に [Hyper-V の上限](https://learn.microsoft.com/en-us/windows-server/virtualization/hyper-v/maximum-scale-limits)とゲスト OS の上限を確認します。

__________________________________________________________________________________

## 役割と配置ごとにアップグレードパスを確認する

クラスター外のサーバーでは、インストールメディアを使った 2019 から 2022 または 2025 への直接のインプレースアップグレードが可能です。[アップグレードの対応表](https://learn.microsoft.com/en-us/windows-server/get-started/install-upgrade-migrate)で役割、エディション、インストールの種類、言語を確認します。

フェールオーバークラスターのローリング OS アップグレードは、一度に一つのバージョンだけ進めます。2019、2022、2025 の順です。適用する手順は[役割と機能の対応表](https://learn.microsoft.com/en-us/windows-server/get-started/upgrade-migrate-roles-features)で確認します。 ローリングアップグレードは、クラスター化された Hyper-V やスケールアウトファイルサーバーなど、対象となるワークロードに限って実施します。Azure Local のフェールオーバークラスターには Lifecycle Manager を使います。

役割の対応表では、DNS サーバー、DHCP サーバー、Web サーバー（IIS）はインプレースアップグレードと移行の両方に対応しています。別のホストに役割を移す場合は移行を選びます。

Active Directory Domain Services について Microsoft は[新しいドメインコントローラーを追加し、旧コントローラーを降格する方法](https://learn.microsoft.com/en-us/windows-server/identity/ad-ds/deploy/upgrade-domain-controllers)を推奨します。Azure VM では [Azure VM のアップグレード手順](https://learn.microsoft.com/en-us/azure/virtual-machines/windows-in-place-upgrade)を読み、マネージドディスクの要件を確認します。

## 結論

Server 2022 ではセキュリティ、管理、容量に関する選択肢が増えます。必要な機能とアプリの対応状況を照らし合わせ、復元手順も用意します。

対応済みのワークロードでは、まず 2025 を評価します。互換性上の制約があれば 2022 を選び、2019 の継続には期限を設けます。日程を決める前にパスを確認し、復元を試し、切り戻し条件を記録します。
