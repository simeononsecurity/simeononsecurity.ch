---
title: "CompTIA Network+ N10-009 コースとトラブルシューティング演習"
date: 2023-07-28
toc: true
draft: false
description: "段階的な実習、3件の障害を扱う最終課題、配布ログ、IPv6の戻り経路演習でN10-009のトラブルシューティングを練習します。"
lastmod: 2027-01-02
genre: ["CompTIA Network+", "N10-009", "ネットワーキング", "認定コース"]
tags: ["CompTIA Network+", "N10-009", "ネットワークラボ", "ネットワークの概念", "ネットワーク実装", "ネットワーク運用", "ネットワークセキュリティ", "ネットワークのトラブルシューティング", "試験対策"]
course_landing: true
course_keywords: ["ネットワークのトラブルシューティング"]
cover: "/img/cover/A_cartoon_illustration_of_a_person_holding_a_Network.webp"
coverAlt: "Network+認定バッジを手にした人物が、ネットワーク機器とケーブルに囲まれている様子を描いたイラスト。Network+マスタリーコースを表しています。"
coverCaption: "ネットワーキングのキャリアを後押しする"
---

**N10-009試験には5つのドメインがあります。** 試験を予約する前に、公式の目標を使って各トピックを確認してください。このコースは学習ガイドであり、監督下での設定演習の代わりにはなりません。

| ドメイン | 比重 | 学習の焦点 |
|---|---|---:|
| **ネットワークの概念** | 23% | プロトコル、アドレス指定、ポート、アーキテクチャ |
| **ネットワーク実装** | 20% | ルーティング、スイッチング、ワイヤレス、物理的な設置 |
| **ネットワーク運用** | 19% | 監視、文書化、サービス、復旧 |
| **ネットワークセキュリティ** | 14% | アクセス、セグメンテーション、堅牢化、脅威 |
| **ネットワークのトラブルシューティング** | 24% | 手法、障害の切り分け、ツール、証拠 |

## リソース

現在のトピック名は[N10-009の第6.0版（PDF）](https://lecbyo.files.cmp.optimizely.com/download/35a7403ab73211ef9dcda6f347fbf652)で確認してください。下の AzureEdge リンクは旧版の 4.0 を参照しています。

- [CompTIA試験に合格するためのヒント](/articles/tips-and-tricks-for-passing-comptia-exams/)
- [Network+ 練習テスト](/network-plus-practice-test/)
- [公式Network+ N10-009試験目標](https://comptiacdn.azureedge.net/webcontent/docs/default-source/exam-objectives/comptia-network-n10-009-exam-objectives-%284-0%29-%281%29.pdf?sfvrsn=f31cc6c4_4)
- [Professor MesserのNetwork Plus動画](https://www.youtube.com/watch?v=As6g6IXcVa4&list=PLG49S3nxzAnlCJiCrOYuRYb6cne864a7G/)
- [追加の学習リソース](/recommendations/learning_resources/)

## ドメイン1: ネットワークの概念（23%）

{{< figure src="networking-fundamentals-osi-model.webp" alt="相互接続されたネットワークノードを表示し、OSIモデルの層とその機能を説明する情報図。各層は色分けしてラベル付けされ、層とその相互作用を理解するための視覚的なガイドになっています。" caption="ネットワーク層をたどる: OSIモデルの基礎を学ぶ視覚ガイド。" >}}

### [OSI パケット追跡と仮想ネットワーク](/network-plus/networking-fundamentals-osi-model-topologies-network-types/) {#ネットワーキングの基礎入門}

- ネットワーキングの基礎の重要性の紹介
- OSIモデルとカプセル化の概念の概要
- ネットワークトポロジとその特性の検討
- OSIモデルの7つの層の詳細な説明
- 各層に関連する機能、プロトコル、例
- データ伝送におけるカプセル化の役割の強調
- バス、スター、リング、メッシュ、ハイブリッドなど、さまざまなネットワークトポロジの検討
- 各トポロジの利点、欠点、ユースケース
- トポロジがネットワーク性能と障害耐性に与える影響の説明
- LAN、WAN、MAN、PAN、WLANの比較
- 各ネットワーク種別の範囲と典型的なユースケースの理解
- クライアントサーバー型ネットワークとピアツーピア型ネットワークの違い
- ルーターを通過するICMPとHTTPを追跡し、リンク復旧を確認し、現代のネットワーク方式を比較

[仮想スイッチで VLAN 割り当ての違いを見つける](/network-plus/networking-fundamentals-osi-model-topologies-network-types/#find-virtual-switch-vlan-mismatch)

[GRE トンネルが何を保護するか確認する（目標 1.4 と 1.8）](/network-plus/networking-fundamentals-osi-model-topologies-network-types/#verify-gre-forwarding-and-ipsec-protection)

### [ケーブル、コネクター、IPアドレス指定 (英語)](https://simeononsecurity.com/network-plus/cables-connectors-ip-addressing-guide/) {#ケーブルコネクターipアドレス指定}

- さまざまなケーブル種別と適切な用途の概要
- コネクター、終端規格、ファイバー種別の説明
- サブネットの設定とIPアドレス指定方式の理解

### [ポート、プロトコル、ネットワークサービス (英語)](https://simeononsecurity.com/network-plus/mastering-network-ports-protocols-guide-secure-communication-networking/) {#ポートプロトコルネットワークサービス}

- 一般的なポートとプロトコル、およびその用途の説明
- 安全な通信のための暗号化された代替手段の紹介
- IPプロトコル種別とコネクション指向およびコネクションレスの理解

### [ネットワークサービス、DHCP、DNS、安全な時刻同期](/network-plus/network-services-connectivity-options-architecture/) {#ネットワークサービス接続オプションアーキテクチャ}

- DHCP、DNS、NTPサービスとその機能の検討
- [DHCP リース取得障害でクライアント、リレー、サーバーの記録を比較する](/network-plus/network-services-connectivity-options-architecture/#locate-failed-dhcp-lease)
- [時刻サンプルの取得時刻、時刻差、認証結果を確認する](/network-plus/network-services-connectivity-options-architecture/#verify-authenticated-time-source)
- [暗号化された接続で DNSSEC を確認する](/network-plus/network-services-connectivity-options-architecture/#check-dnssec-over-encrypted-dns)
- [DNSのネガティブキャッシュを診断する](/network-plus/network-services-connectivity-options-architecture/#diagnose-cached-negative-dns-answer)
- 企業ネットワークとデータセンターの基本的なアーキテクチャの理解
- クラウドの概念と接続オプションの要約
- ストレージエリアネットワークにおける各種接続方式の説明
- Fibre Channel、FCoE、iSCSI技術の説明

### [クラウドコンピューティングとインフラストラクチャの概念 (英語)](https://simeononsecurity.com/network-plus/cloud-computing-infrastructure-concepts/) {#クラウドコンピューティングとインフラストラクチャの概念}

- 展開モデルの理解: パブリック、プライベート、ハイブリッド、コミュニティ
- サービスモデルの説明: SaaS、IaaS、PaaS、DaaS
- Infrastructure as Codeと、自動化におけるその重要性の紹介
- クラウドコンピューティングとマルチテナンシーにおけるセキュリティ上の影響の検討
- ネットワークにおける弾力性と拡張性の概念の理解
- ネットワークセキュリティ対策の重要性の強調


## ドメイン2: ネットワーク実装（20%）

{{< figure src="network-devices-management.webp" alt="ルーター、スイッチ、アクセスポイントなど、さまざまなネットワーク機器があるコントロールパネルを管理するネットワーク技術者を描いた画像。技術者はケーブルを接続し、設定を行い、ネットワーク性能を最適化しています。機器は分かりやすいようにラベル付けと色分けがされています。" caption="ネットワークを使いこなす: ネットワーク機器の効率的な管理。" >}}

### [ネットワークデバイス入門 (英語)](https://simeononsecurity.com/network-plus/introduction-to-networking-devices-roles-features-comparison/) {#ネットワークデバイス入門}

- ネットワークデバイスの概要とその役割
- レイヤー2スイッチ、ルーター、ハブ、アクセスポイントなどの説明
- さまざまなネットワークデバイスの比較とその機能

### [ルーティング技術と概念](/network-plus/routing-technologies-concepts/)

- [送信キューの遅延を確認する](/network-plus/routing-technologies-concepts/#verify-egress-queue-delay)

- 動的ルーティングプロトコルの理解: RIP、OSPF、EIGRP、BGP
- リンクステート、ディスタンスベクター、ハイブリッドのルーティングプロトコルの説明
- スタティックルーティングとデフォルトルートの設定と使用

### [QoS のキュー、シェーピング、ポリシング（英語）](https://simeononsecurity.com/network-plus/bandwidth-management-qos-networkplus-certification-exam-guide/) {#帯域幅管理とqos}

- [バースト時のキューの増加量を計算し、レート制御を選ぶ（英語）](https://simeononsecurity.com/network-plus/bandwidth-management-qos-networkplus-certification-exam-guide/#shape-or-police-a-traffic-burst)

- 帯域幅管理とトラフィックシェーピングの紹介
- サービス品質（QoS）の原則と技術の説明
- ネットワークトラフィックを優先するためのQoSの実装

### [イーサネットスイッチングの機能と設定 (英語)](https://simeononsecurity.com/network-plus/ethernet-switching-vlans-port-configurations-security/) {#イーサネットスイッチングの機能と設定}

- VLANとVoice VLANの設定と展開
- ポート設定、タグ付け、アグリゲーションの説明
- ポートセキュリティ、ミラーリング、ジャンボフレームの実装

### [ARP バインディングと IPv6 アドレス競合の確認](/network-plus/address-resolution-protocol-arp-neighbor-discovery-protocol-ndp/) {#アドレス解決プロトコルarpと近隣探索プロトコル}

- ARPの理解と、IPアドレスをMACアドレスに解決する役割
- IPv6ネットワークにおける近隣探索プロトコル（NDP）の説明
- ARPとNDPに関連する一般的な問題のトラブルシューティング

[DHCP と固定アドレスの ARP 検査記録を比較する](/network-plus/address-resolution-protocol-arp-neighbor-discovery-protocol-ndp/#compare-dai-binding-evidence)

[IPv6 アドレスの競合からの復旧を確認する](/network-plus/address-resolution-protocol-arp-neighbor-discovery-protocol-ndp/#verify-ipv6-address-conflict)

### [ワイヤレスの標準と技術](/network-plus/network-plus-course-wireless-standards-technologies/)

- 802.11の各種標準の検討: a、b、g、n、ac、ax
- ワイヤレスネットワークにおける周波数、到達距離、チャネルボンディング
- アンテナ種別、暗号化標準、SSID設定の概要

### [セルラー技術とワイヤレス通信 (英語)](https://simeononsecurity.com/network-plus/network-plus-course-cellular-technologies-wireless-communication/) {#セルラー技術とワイヤレス通信}

- セルラー技術の理解: CDMA、GSM、LTE、3G、4G、5G
- ワイヤレス通信におけるMIMOとMU-MIMOの概念の検討
- セルラーネットワークの進歩と影響の分析


## ドメイン3: ネットワーク運用（19%）

{{< figure src="network-performance-monitoring.webp" alt="リアルタイムの性能指標、ログ、環境センサーのデータを表示する複数の画面を備えたネットワークオペレーションセンター（NOC）を描いた画像。技術者がネットワークの性能を監視、管理し、問題に対応しています。NOCは整理され、高度な監視ツールが備わっています。" caption="ネットワーク性能の最適化: ネットワークオペレーションセンター（NOC）の内部。" >}}

### [性能の監視と管理 (英語)](https://simeononsecurity.com/network-plus/network-plus-course-performance-monitoring-management/) {#性能の監視と管理}
- 性能指標とセンサーの紹介
- デバイスやシャーシの性能指標の理解
- 温度、CPU使用率、メモリの監視
- ネットワーク指標: 帯域幅、遅延、ジッター
- SNMP（簡易ネットワーク管理プロトコル）の概要
- トラップ、OID、MIBを使った監視

### [ネットワークログとロギング (英語)](https://simeononsecurity.com/network-plus/network-plus-course-understanding-importance-network-logs-logging/) {#ネットワークログとロギング}
- ネットワークデバイスのログの重要性
- ログレビューとその意義
- ログの種類: トラフィックログ、監査ログ、syslog
- ロギングレベルと重大度レベル
- インターフェイスの統計と状態、およびその解釈
- インターフェイスのエラーやアラートの監視

### [環境要因とセンサー (英語)](https://simeononsecurity.com/network-plus/environmental-factors-sensors-network-monitoring/) {#環境要因とセンサー}
- 環境要因の監視: 温度、湿度、電気
- 浸水の監視と、ネットワークへの影響の重要性
- ベースラインと、ネットワーク監視におけるその意義
- ネットワーク分析のためのNetFlowデータの概要
- ネットワークの稼働時間と停止時間の追跡

### [計画、手順、ポリシー (英語)](https://simeononsecurity.com/network-plus/network-plus-course-plans-procedures-policies/) {#計画手順ポリシー}
- ネットワーク運用における計画と手順の紹介
- 変更管理と、ネットワークの安定性維持における役割
- インシデント対応計画、災害復旧計画、事業継続計画
- システムライフサイクルと、ネットワーク運用への影響
- ネットワーク管理のための標準作業手順（SOP）

### [文書化とポリシー (英語)](https://simeononsecurity.com/network-plus/network-plus-course-documentation-policies-network-management/) {#文書化とポリシー}
- 組織の文書とポリシーの重要性
- 一般的な文書の概要: ネットワーク図、配線図
- サイト調査報告書と監査・評価報告書
- ベースライン設定と、ネットワーク管理におけるその役割
- 一般的な契約の理解: NDA、SLA、MOU

### [ネットワークの可用性と回復力 (英語)](https://simeononsecurity.com/network-plus/network-availability-resilience-enhancement/) {#ネットワークの可用性と回復力}
- 高可用性（HA）と災害復旧（DR）の概念の説明
- ロードバランシングと、ネットワークの可用性確保における役割
- 冗長化のためのマルチパスとNICチーミング
- ネットワークの回復力を高める冗長ハードウェアとクラスタリング
- ネットワークの稼働を支える設備とインフラストラクチャのサポート

### [バックアップと復元 (英語)](https://simeononsecurity.com/network-plus/network-plus-course-backup-restore-network-stability-resilience/) {#バックアップと復元}
- ネットワークデバイスのバックアップと復元の重要性
- デバイスの状態と設定のバックアップと復元
- 各種復旧サイトの理解: コールド、ウォーム、ホット、クラウド
- 冗長化と高可用性（HA）メカニズムの実装
- ネットワーク運用におけるMTTR、MTBF、RTO、RPO

## ドメイン4: ネットワークセキュリティ（14%）

{{< figure src="network-security-administration.webp" alt="ネットワーク管理者がネットワークファイアウォールを設定し、アクセス制御リスト（ACL）を実装し、ネットワークデバイスのパッチとファームウェアの更新を管理している様子を描いた画像。管理者はネットワークセキュリティを強化し、脆弱性から保護するために熱心に作業しています。" caption="ネットワークセキュリティの強化: 管理者の警戒が実を結ぶ。" >}}

### [ネットワークの堅牢化技術 (英語)](https://simeononsecurity.com/network-plus/network-plus-course-network-hardening-techniques/) {#ネットワークの堅牢化技術}
- ネットワークの堅牢化の紹介
- ネットワークの堅牢化のベストプラクティス
- SNMP（簡易ネットワーク管理プロトコル）の保護
- ルーターアドバタイズメント（RA）ガードの実装
- ポートセキュリティと動的ARPインスペクションの設定
- コントロールプレーンポリシングとプライベートVLAN

### [物理セキュリティとその重要性 (英語)](https://simeononsecurity.com/network-plus/network-plus-course-importance-of-physical-security/) {#物理セキュリティとその重要性}
- 物理セキュリティの意義の理解
- 物理セキュリティのベストプラクティスの実装
- スイッチポートの保護と不要なサービスの無効化
- デフォルトパスワードの変更とパスワードの複雑さの強制
- DHCPスヌーピングの実装とデフォルトVLANの変更

### [パッチとファームウェアの管理 (英語)](https://simeononsecurity.com/network-plus/network-plus-course-firmware-and-patch-management/) {#パッチとファームウェアの管理}
- ネットワークセキュリティにおけるパッチとファームウェア管理の重要性
- パッチとファームウェア更新の管理のベストプラクティス
- アクセス制御リストとロールベースアクセスの設定
- ファイアウォールのルールと暗黙的・明示的な拒否の理解
- ワイヤレスセキュリティの考慮事項とベストプラクティス

### [ワイヤレスセキュリティとIoTアクセス](/network-plus/network-plus-course-wireless-security-iot-access/)
- MACフィルタリングと適切なアンテナ配置の実装
- ワイヤレスネットワークに適した出力レベルの設定
- ワイヤレスクライアント分離とゲストネットワーク分離の設定
- 事前共有キー（PSK）とEAP（拡張認証プロトコル）の理解
- ワイヤレスセキュリティを強化するジオフェンシングとキャプティブポータルの検討
- IoTアクセスの考慮事項とIoTデバイスの保護

### [検知と防止の手法 (英語)](https://simeononsecurity.com/network-plus/network-plus-course-detection-prevention-methods/) {#検知と防止の手法}
- ネットワークセキュリティの各種検知手法の検討
- カメラベースの検知とモーション検知の実装
- 資産タグと改ざん検知メカニズムの使用
- 従業員教育と、防止におけるその役割
- バッジリーダーや生体認証などのアクセス制御ハードウェアの実装
- ラック、キャビネット、アクセス制御前室の施錠の重要性

### [資産の廃棄とデータ消去 (英語)](https://simeononsecurity.com/network-plus/network-plus-course-asset-disposal-sanitization-network-security/) {#資産の廃棄とデータ消去}
- ネットワークセキュリティにおける資産廃棄のベストプラクティス
- 工場出荷時設定へのリセットと設定の消去
- データセキュリティを確保するための廃棄前のデバイスの消去
- ネットワーク資産を安全に廃棄する適切な方法


## ドメイン5: ネットワークのトラブルシューティング（24%）

{{< figure src="network-troubleshooting-technician.webp" alt="ケーブルテスターやネットワークソフトウェアツールを入れたノートパソコンなどの診断ツールを使って、ネットワーク接続の問題をトラブルシューティングし解決するネットワーク技術者を描いた画像。技術者の周囲にはネットワークラックとケーブルがあります。" caption="実際のネットワークのトラブルシューティング: 接続問題を解決する技術者。" >}}

### [ネットワークのトラブルシューティング手法](/network-plus/network-troubleshooting-methodology/)

- ネットワークのトラブルシューティングの紹介
- 問題の特定: 情報の収集、ユーザーへの質問、症状の判断
- 推定原因の理論の確立: 複数のアプローチの検討とOSIモデルの活用
- 原因を特定するための理論の検証: 理論の確認または再構築
- 行動計画の策定: 問題の解決と潜在的な影響の特定
- 解決策の実装またはエスカレーション: 問題の修正、必要に応じたエスカレーション
- システム全体の機能の検証: 問題が解決したことの確認と予防策の実装
- 調査結果、行動、結果、学んだ教訓の文書化。チケットを閉じる前に、利用者が当初の作業を完了できたことを確認します。
- [切り戻し手順を含めて修正を計画する](/network-plus/network-troubleshooting-methodology/#plan-a-scoped-repair)

### [ケーブル接続の問題のトラブルシューティング (英語)](https://simeononsecurity.com/network-plus/network-plus-course-troubleshooting-cable-connectivity-issues/) {#ケーブル接続の問題のトラブルシューティング}
- 一般的なケーブルの考慮事項: スループット、速度、距離
- シールド付きケーブルとシールドなしケーブル、プレナムケーブル、ライザー対応ケーブルの理解
- ケーブルの用途の検討: ロールオーバー・コンソールケーブル、クロスケーブル、イーサネット経由の給電（PoE）
- 一般的なケーブル問題のトラブルシューティング: 減衰、干渉、誤ったピン配列、不良ポート、オープン・ショートなど
- ケーブルのトラブルシューティングに必要なツール: ケーブル圧着工具、パンチダウンツール、トーンジェネレーター、ケーブルテスターなど

### [ネットワークツール、ゲートウェイ復旧、隣接機器の確認](/network-plus/network-plus-course-network-software-tools-commands/) {#ネットワークソフトウェアツールとコマンド}
- 必須のネットワークソフトウェアツールの検討: WiFiアナライザー、プロトコルアナライザー、帯域速度テスターなど
- コマンドラインツールの理解: ping、ipconfig/ifconfig/ip、nslookup/dig、traceroute/tracertなど
- トラブルシューティング向けの基本的なネットワークプラットフォームコマンド: `show interface`、`show config`、`show route`など。実行前に、機器の OS に対応するコマンド構文を確認してください。
- ネットワークソフトウェアツールとコマンドを使う際の考慮事項: デバイス設定の確認、ルーティングテーブルなど
[アップリンクに接続されたスイッチを確認する](/network-plus/network-plus-course-network-software-tools-commands/#verify-uplink-neighbor)

### [一般的なネットワーク問題のトラブルシューティング (英語)](https://simeononsecurity.com/network-plus/network-plus-course-troubleshooting-general-networking-issues/) {#一般的なネットワーク問題のトラブルシューティング}
- 一般的なネットワーク問題: コリジョン、ブロードキャストストーム、重複したMACアドレスやIPアドレス、非対称ルーティングなど
- 特定の問題に対するトラブルシューティング技術: スイッチングループ、ルーティングループ、DHCPサーバーの問題など
- ネットワーク性能の考慮事項とベースライン
- セキュリティ関連の問題への対応: ファイアウォール設定、ブロックされたサービス・ポート・アドレスなど
- DNS、NTP、BYOD、ライセンス機能の課題の検討

## 段階的なN10-009ラボ

Cisco Networking Academyが提供する最新の安定版（ベータ版以外）の**Cisco Packet Tracer**を使用してください。ベースラインはPacket Tracerの組み込みデバイスだけを使います。IOSイメージのダウンロードは不要です。プロジェクトは本番ネットワークから分離してください。

**前提条件:** 現在のPacket Tracerリリースが対応するコンピューター、無料のCisco Networking Academyアカウント、ソフトウェアのインストールとプロジェクトファイルの保存が許可されていること。

**時間:** 29のチェックポイントに20〜30時間、実技の最終試験に3時間を見込んでください。

### トポロジ

```text
インターネットクラウド
     |
    R2
     |
    R1
     |
    SW1 ===== SW2 ---- SRV1
     |         | \
   PC-A      PC-B AP1 )) LAP1
                  AP2 )) IOT1
```

- **R1**はキャンパスのVLANをルーティングし、`10.255.0.0/30`を介してR2に接続します。
- **R2**はWANエッジを表します。そのループバック`198.51.100.1/32`は外部のテスト対象を表します。
- **SW1**と**SW2**は、後のVLAN、スパニングツリー、アグリゲーションの作業のために2本のリンクを使います。
- **AP1**はVLAN 10でスタッフ用SSIDを提供します。**AP2**はVLAN 40でIoT用SSIDを提供します。
- **PC-A**、**PC-B**、**LAP1**、**IOT1**はテスト用のエンドポイントを提供します。
- **SRV1**はVLAN 30の`10.10.30.10/24`でSW2に接続します。レッスンが追加するにつれて、サポート対象のPacket Tracerサービスを提供します。

### アドレス計画

| セグメント | IPv4プレフィックス | IPv6ドキュメント用プレフィックス | ゲートウェイ |
|---|---|---|---|
| **VLAN 10 ユーザー** | `10.10.10.0/24` | `2001:db8:10::/64` | `.1`と`::1` |
| **VLAN 20 音声** | `10.10.20.0/24` | `2001:db8:20::/64` | `.1`と`::1` |
| **VLAN 30 サーバー** | `10.10.30.0/24` | `2001:db8:30::/64` | `.1`と`::1` |
| **VLAN 40 IoT** | `10.10.40.0/24` | `2001:db8:40::/64` | `.1`と`::1` |
| **VLAN 99 管理** | `10.10.99.0/24` | `2001:db8:99::/64` | `.1`と`::1` |
| **R1からR2** | `10.255.0.0/30` | `2001:db8:255::/64` | R1 `.1`、R2 `.2` |

`2001:db8::/32`ブロックはドキュメント用に予約されています。ラボでは、実際のIPv6割り当てとの衝突を避けるためにこれを使います。

基準構成ではR2へのIPv4接続を検証します。R2用に予約したIPv6トランジットアドレスは、プロジェクトの別コピーでオプションの[IPv6の戻り経路演習（英語）](https://simeononsecurity.com/network-plus/network-plus-course-troubleshooting-general-networking-issues/#verify-an-ipv6-return-path-objectives-21-and-53)を進める際に設定します。

### Packet Tracerを合法的に入手する

1. Cisco Networking Academyアカウントを作成するか、既存のアカウントを使用します。
2. Ciscoの無料コース[Cisco Packet Tracer の入門コース](https://www.netacad.com/courses/getting-started-cisco-packet-tracer/1000)に登録します。
3. コースから最新の安定版（ベータ版以外）のインストーラーをダウンロードします。ミラー、共有インストーラー、サードパーティのIOSイメージは使わないでください。
4. 使用しているオペレーティングシステム用のパッケージをインストールし、Ciscoのライセンスに同意してサインインします。
5. **Help > About**を開きます。バージョンを`00-environment.md`に記録します。

### デバイス一覧

次の組み込みデバイスを追加します:

| ラボ名 | Packet Tracerデバイス | 数量 |
|---|---|---:|
| **R1、R2** | 2911ルーター | 2 |
| **SW1、SW2** | 2960スイッチ | 2 |
| **SRV1** | Server-PT | 1 |
| **PC-A、PC-B** | PC-PT | 2 |
| **LAP1** | Laptop-PT | 1 |
| **AP1、AP2** | AccessPoint-PT | 2 |
| **IOT1** | 任意のワイヤレスIoT端末 | 1 |

### 正確なポートマップ

| デバイスポート | 接続先ポート | 役割 |
|---|---|---|
| **R1 G0/0** | R2 G0/0 | ルーティングされたトランジット |
| **R1 G0/1** | SW1 G0/1 | 802.1Qキャンパストランク |
| **SW1 G0/2** | SW2 G0/1 | 802.1Qスイッチ間トランク |
| **SW1 F0/1** | PC-A F0 | VLAN 10アクセス |
| **SW2 F0/1** | SRV1 F0 | VLAN 30アクセス |
| **SW2 F0/2** | PC-B F0 | VLAN 10アクセス |
| **SW2 F0/3** | AP1 Port 0 | VLAN 10スタッフ用アクセス |
| **SW2 F0/4** | AP2 Port 0 | VLAN 40 IoTアクセス |
| **LAP1 Wireless0** | AP1無線 | スタッフ用ワイヤレス |
| **IOT1 ワイヤレス** | AP2無線 | IoTワイヤレス |

有線接続にはすべて銅線のストレートスルーケーブルを使用します。これらのデバイスモデルでは、Packet Tracerがイーサネットの媒体依存クロスオーバーを処理します。

### ベースラインのルーター設定

R1で次の設定を入力します:

```console
enable
configure terminal
hostname R1
no ip domain-lookup
ipv6 unicast-routing
interface g0/0
 description Transit_to_R2
 ip address 10.255.0.1 255.255.255.252
 ipv6 address 2001:db8:255::1/64
 no shutdown
interface g0/1
 no shutdown
interface g0/1.10
 encapsulation dot1Q 10
 ip address 10.10.10.1 255.255.255.0
 ipv6 address 2001:db8:10::1/64
interface g0/1.20
 encapsulation dot1Q 20
 ip address 10.10.20.1 255.255.255.0
 ipv6 address 2001:db8:20::1/64
interface g0/1.30
 encapsulation dot1Q 30
 ip address 10.10.30.1 255.255.255.0
 ipv6 address 2001:db8:30::1/64
interface g0/1.40
 encapsulation dot1Q 40
 ip address 10.10.40.1 255.255.255.0
 ipv6 address 2001:db8:40::1/64
interface g0/1.99
 encapsulation dot1Q 99
 ip address 10.10.99.1 255.255.255.0
 ipv6 address 2001:db8:99::1/64
ip route 0.0.0.0 0.0.0.0 10.255.0.2
end
copy running-config startup-config
```

R2で次の設定を入力します:

```console
enable
configure terminal
hostname R2
no ip domain-lookup
interface g0/0
 description Transit_to_R1
 ip address 10.255.0.2 255.255.255.252
 no shutdown
interface loopback0
 ip address 198.51.100.1 255.255.255.255
ip route 10.10.0.0 255.255.0.0 10.255.0.1
end
copy running-config startup-config
```

### ベースラインのスイッチ設定

両方のスイッチで次の共通ブロックを入力します:

```console
enable
configure terminal
vlan 10
 name USERS
vlan 20
 name VOICE
vlan 30
 name SERVERS
vlan 40
 name IOT
vlan 99
 name MANAGEMENT
end
```

SW1で次を入力します:

```console
configure terminal
hostname SW1
interface g0/1
 description Trunk_to_R1
 switchport mode trunk
 switchport trunk allowed vlan 10,20,30,40,99
interface g0/2
 description Trunk_to_SW2
 switchport mode trunk
 switchport trunk allowed vlan 10,20,30,40,99
interface f0/1
 description PC-A
 switchport mode access
 switchport access vlan 10
 spanning-tree portfast
interface vlan 99
 ip address 10.10.99.11 255.255.255.0
 no shutdown
ip default-gateway 10.10.99.1
end
copy running-config startup-config
```

SW2で次を入力します:

```console
configure terminal
hostname SW2
interface g0/1
 description Trunk_to_SW1
 switchport mode trunk
 switchport trunk allowed vlan 10,20,30,40,99
interface f0/1
 description SRV1
 switchport mode access
 switchport access vlan 30
 spanning-tree portfast
interface f0/2
 description PC-B
 switchport mode access
 switchport access vlan 10
 spanning-tree portfast
interface f0/3
 description AP1_STAFF
 switchport mode access
 switchport access vlan 10
 spanning-tree portfast
interface f0/4
 description AP2_IOT
 switchport mode access
 switchport access vlan 40
 spanning-tree portfast
interface vlan 99
 ip address 10.10.99.12 255.255.255.0
 no shutdown
ip default-gateway 10.10.99.1
end
copy running-config startup-config
```

### エンドポイントの設定

各エンドポイントで**Desktop > IP Configuration**を使用します:

| エンドポイント | IPv4アドレス | マスク | ゲートウェイ | DNS |
|---|---|---|---|---|
| **PC-A** | `10.10.10.10` | `255.255.255.0` | `10.10.10.1` | `10.10.30.10` |
| **PC-B** | `10.10.10.20` | `255.255.255.0` | `10.10.10.1` | `10.10.30.10` |
| **SRV1** | `10.10.30.10` | `255.255.255.0` | `10.10.30.1` | `10.10.30.10` |

各アクセスポイントの**Config**タブを開きます。AP1にはSSID `LAB-STAFF`、AP2にはSSID `LAB-IOT`を設定します。利用可能な場合はWPA2-PSKを選択します。ラボ専用のキーを作成し、提出するスクリーンショットに含めないでください。LAP1をAP1に、IOT1をAP2に参加させます。LAP1に`10.10.10.30/24`、IOT1に`10.10.40.30/24`を、それぞれのVLANゲートウェイとともに割り当てます。

### ベースラインの検証

次を実行します:

```console
R1# show ip interface brief
R1# show ip route
SW1# show vlan brief
SW1# show interfaces trunk
SW2# show mac address-table dynamic
PC-A> ping 10.10.10.1
PC-A> ping 10.10.30.10
PC-A> tracert 198.51.100.1
```

期待される結果:

- R1のG0/0とG0/1が`up/up`を示す。
- R1が5つのVLANすべてと`10.255.0.0/30`の接続ルートを一覧表示する。
- SW1とSW2がVLAN 10、20、30、40、99を一覧表示する。
- トランクが5つのVLANすべてを許可する。
- PC-Aがゲートウェイ、SRV1、R2のループバックに到達する。
- `198.51.100.1`へのトレースが`10.10.10.1`と`10.255.0.2`を経由する。

ファイルを`network-plus-n10-009-baseline.pkt`として保存します。その後、各チェックポイント用に2つ目のコピーを保存します。ベースラインファイルは編集しないでください。

### Packet Tracerの制限と提供された証拠を使うルート

Packet TracerはN10-009のすべての技術を再現するわけではありません。実際のPacket Tracerでの作業は、選択したデバイスがそのコマンドやサービスをサポートする場合にだけ行います。それ以外は、対応するレッスンの記入済みサンプル証拠を使用します。

| トピック | コースのルート |
|---|---|
| **ケーブルマップ、光レベル、OTDR、PoE予算** | 提供された物理層の証拠を分析します。シミュレーションで測定したと主張しないでください。 |
| **温度、湿度、水、電力、NetFlow** | 提供されたCSV形式のサンプルとしきい値を分析します。 |
| **LTE、5G、実際のRF調査** | 提供された無線データと調査データを分析します。 |
| **クラウドのIAM、課金、直接接続** | ローカルの紙上設計と提供されたルートポリシーのフィクスチャを使用します。クラウドアカウントや課金は不要です。 |
| **SNMPv3、NTS、PTP、TLSで保護されたsyslog、高度なRADIUS** | Packet Tracerが機能を省いている場合は、提供されたコマンドの記録とイベントサンプルを使用します。 |
| **VRRP、ロードバランサー、クラスター、電力、復旧サイト** | 提供された障害ドメインの記録を使用します。Packet Tracerではリンクとルートのフェイルオーバーだけを実行します。 |
| **物理アクセス、カメラ、バッジ、廃棄、ファームウェア障害** | 架空の記録を使用します。プロジェクトの削除を物理的な制御や媒体の消去として扱わないでください。 |

### ベースラインの設定

1. 正確なデバイス一覧とポートマップを構築します。
2. ルーターとスイッチの設定を適用します。
3. エンドポイントとワイヤレスの設定を適用します。
4. ベースラインの検証コマンドをすべて実行します。
5. チェックポイント1を開始する前に、不一致を修正します。
6. 読み取り専用のベースラインを保存し、デバイス設定をエクスポートします。

**期待されるベースラインの証拠:** 各エンドポイントがゲートウェイに到達します。PC-AがSRV1に到達します。R1が`10.255.0.2`でR2に到達します。スイッチのMACテーブルが、接続された各エンドポイントを期待されるアクセスポートに一覧表示します。

**ベースラインの成果物:** `00-topology.png`、`00-address-plan.md`、`00-connectivity.txt`、エクスポートした設定を保存します。シミュレーターの名前とバージョンを記録します。

### チェックポイントのルール

各レッスンは番号付きの成果物を生成します。各成果物には次を含める必要があります:

- 目的、影響を受けるデバイス、リスク、ロールバック手順を含む**変更記録**
- コマンド、キャプチャ、図、カウンター、記録からの**変更前の証拠**
- 割り当てられた制御された障害からの**障害の証拠**
- 障害を取り除いた後の**復旧の証拠**
- 復元したスナップショットまたは保持した承認済みの変更を明示する**クリーンアップの記述**

期待される証拠が一致し、証拠から障害を診断でき、クリーンアップ後にサービスが戻り、指定した成果物が存在する場合に、チェックポイントは合格です。

## 実技の最終試験

`network-plus-n10-009-baseline.pkt`のコピーから始めます。学習者がパートナーを必要としないように、次の3つの固定の障害を使用します:

1. SW2で`interface g0/1`と`switchport trunk allowed vlan 10,20,40,99`を入力します。
2. PC-Aで**Desktop > IP Configuration**を開き、デフォルトゲートウェイを`10.10.10.254`に置き換えます。
3. R2で`ip route 10.10.0.0 255.255.0.0 10.255.0.1`を削除し、`ip route 10.10.0.0 255.255.0.0 Null0`を追加します。

下の修復手順を読まずに、1つずつ障害を適用します。障害のあるコピーをそれぞれ保存します。コースの手法で診断し、修復します。

1. チケットを起票し、範囲、影響を受けるユーザー、安全上の制限、開始時刻を記録します。
2. 期待されるパケットの経路を図に描きます。
3. インターフェイス、VLAN、ルート、アドレス、名前解決、サービスの証拠を収集します。
4. 少なくとも2つの仮説を順位付けします。影響が最も小さい仮説から検証します。
5. 確認した原因を、書面の変更記録を通じて修復します。
6. 修復後に、ユーザートラフィック、管理トラフィック、ログ、時刻、監視を検証します。
7. クリーンなスナップショットを復元し、主要な接続テストを繰り返します。

**提出物:** `final-ticket.md`、`final-topology.png`、`final-before.txt`、`final-captures.pcapng`、`final-changes.md`、`final-after.txt`、`final-configs/`。

**期待される診断:** 障害1は、VLAN 10のトラフィックがトランクを通過し続ける一方で、SRV1を切り離します。障害2は、PC-Aがローカルサブネットの外に出られなくします。障害3は、R1からのトラフィックの送信を許可しますが、R2からの戻り経路を壊します。

**修復の確認:** SW2の許可リストを`10,20,30,40,99`に戻し、PC-Aのゲートウェイを`10.10.10.1`に戻し、R2のNull0ルートを削除し、`ip route 10.10.0.0 255.255.0.0 10.255.0.1`を復元します。ベースラインのコマンドを繰り返し、出力を`00-connectivity.txt`と比較します。

**合格条件:** 3つの障害をすべて特定し、無関係な変更を避け、変更前と変更後の証拠を保持し、必要なサービスをすべて復元し、各パケットの経路を説明し、正確なベースラインの状態に戻ります。

### 配布資料を使った最終実技試験

シミュレーターやパケットキャプチャーが利用できない場合は、3件の障害を扱う最終試験で**配布記録を使う方法**を選びます。各行は正常な基準状態から始めた別々の試験です。PC-A と PC-B は VLAN 10、SRV1 は VLAN 30 を使い、ループバックインターフェースは R2 にあります。試験目標 2.1、2.2、5.1、5.3、5.5 を適用します。上にある診断例を見る前に、各行について有力な原因、別の仮説、確認方法を一つずつ記録します。

| 試験 | 障害発生中の観測結果 |
|---|---|
| **A** | PC-A から PC-B と自分のゲートウェイには到達できますが、SRV1 には到達できません。SW1 のトランクは VLAN 30 を許可しています。SW2 のトランクの許可リストは VLAN 10、20、40、99 です。SRV1 のアクセスポートは VLAN 30 で稼働しています。 |
| **B** | PC-A はアドレスを指定すると PC-B と基準構成のゲートウェイに到達できます。PC-A に設定されたゲートウェイは基準構成と異なります。ローカルセグメントでは、設定されたゲートウェイへの ARP 要求に応答がありません。アドレスを指定して SRV1 に接続すると、PC-A は到達できず、PC-B は到達できます。 |
| **C** | PC-A は SRV1 に到達し、R1 は R2 のループバックに到達します。R2 は PC-A からのエコー要求を記録しています。R2 で PC-A 宛てに一致する経路は `Null0` 経由の集約経路です。PC-A に応答は届きません。 |

**記録を比較します。** A では、同じトランクが VLAN 10 の通信を通していても、トランクの許可設定による制限が疑われます。B では、PC-A が同一セグメント上の正しいルーターに直接到達できても、端末のゲートウェイ設定の誤りが疑われます。C では要求が R2 に到達しているので、往路の欠落は原因から外せます。復路の経路検索で選ばれた経路が応答を破棄します。

**修復ごとに結果を確認します。** A では両方の許可リストに VLAN 30 が含まれ、PC-A と PC-B の両方から SRV1 に到達できるはずです。

B ではゲートウェイ設定が基準構成と一致し、PC-A からアドレスを指定して SRV1 に到達できるはずです。

C では R2 が PC-A 宛ての次ホップとして R1 のトランジットインターフェースを選び、PC-A にループバックからの応答が届くはずです。アドレス指定の試験が成功すれば到達性を確認できます。名前を指定してもサービスを利用できない場合は、DNS とサービスを別々に調べます。

**記録に基づく証拠を提出します。** キャプチャーを出力していない試験では、**`final-captures.pcapng`** の代わりに **`final-packet-evidence.txt`** を使います。各抜粋に `supplied`（配布資料）または `observed`（自分で観測）と記し、収集地点、通信方向、結果、報告できる範囲を記録します。配布資料だけを使う場合はトポロジー図を描き、修復後に予想される結果と設定を記載します。合格には3件すべての障害の説明と、修復を確認するための検査項目と期待結果が必要です。サービスの復旧とスナップショットの整理は、シミュレーターで両方を観測するまで未検証と記載します。

## 現在の試験範囲

公式のN10-009目標には5つのドメインがあります。ネットワークの概念が23%、ネットワーク実装が20%、ネットワーク運用が19%、ネットワークセキュリティが14%、ネットワークのトラブルシューティングが24%です。試験を予約する前に、発行元の文書を確認してください。

- [CompTIA Network+ N10-009試験目標](https://comptiacdn.azureedge.net/webcontent/docs/default-source/exam-objectives/comptia-network-n10-009-exam-objectives-%284-0%29-%281%29.pdf?sfvrsn=f31cc6c4_4)
- [CompTIA Network+ N10-009 の現行の試験目標、第 6.0 版（PDF）](https://lecbyo.files.cmp.optimizely.com/download/35a7403ab73211ef9dcda6f347fbf652)
- [IPv6ドキュメント用プレフィックス、RFC 3849](https://www.rfc-editor.org/rfc/rfc3849)

## N10-009 の目標番号別の学習範囲

「現在の試験範囲」にある第 6.0 版の PDF とこの対応表を併用してください。各リンクは該当番号のテーマを扱うレッスンに移動します。細目は PDF で確認し、シミュレーターで扱えない例を記録します。

| 試験目標 | レッスンと学習内容 |
|---|---|
| 1.1 OSI 参照モデル | [ネットワーキングの基礎入門](/network-plus/networking-fundamentals-osi-model-topologies-network-types/) |
| 1.2 アプライアンス、アプリケーション、機能 | [ネットワークデバイス入門 (英語)](https://simeononsecurity.com/network-plus/introduction-to-networking-devices-roles-features-comparison/)、[ネットワークサービス、接続オプション、アーキテクチャ](/network-plus/network-services-connectivity-options-architecture/)、[帯域幅管理とQoS (英語)](https://simeononsecurity.com/network-plus/bandwidth-management-qos-networkplus-certification-exam-guide/) |
| 1.3 クラウドの概念と接続 | [クラウドコンピューティングとインフラストラクチャの概念 (英語)](https://simeononsecurity.com/network-plus/cloud-computing-infrastructure-concepts/)、[ネットワークサービス、接続オプション、アーキテクチャ](/network-plus/network-services-connectivity-options-architecture/) |
| 1.4 ポート、プロトコル、サービス、トラフィックの種類 | [ポート、プロトコル、ネットワークサービス (英語)](https://simeononsecurity.com/network-plus/mastering-network-ports-protocols-guide-secure-communication-networking/) |
| 1.5 伝送媒体とトランシーバー | [ケーブル、コネクター、IPアドレス指定 (英語)](https://simeononsecurity.com/network-plus/cables-connectors-ip-addressing-guide/)、[ケーブル接続の問題のトラブルシューティング (英語)](https://simeononsecurity.com/network-plus/network-plus-course-troubleshooting-cable-connectivity-issues/) |
| 1.6 トポロジー、アーキテクチャ、ネットワークの種類 | [ネットワーキングの基礎入門](/network-plus/networking-fundamentals-osi-model-topologies-network-types/)、[ネットワークサービス、接続オプション、アーキテクチャ](/network-plus/network-services-connectivity-options-architecture/) |
| 1.7 IPv4 ネットワークのアドレス指定 | [ケーブル、コネクター、IPアドレス指定 (英語)](https://simeononsecurity.com/network-plus/cables-connectors-ip-addressing-guide/) |
| 1.8 現代のネットワーク環境 | [クラウドコンピューティングとインフラストラクチャの概念 (英語)](https://simeononsecurity.com/network-plus/cloud-computing-infrastructure-concepts/)、[ネットワークサービス、接続オプション、アーキテクチャ](/network-plus/network-services-connectivity-options-architecture/)、[ネットワークの堅牢化技術 (英語)](https://simeononsecurity.com/network-plus/network-plus-course-network-hardening-techniques/) |
| 2.1 ルーティング技術 | [ルーティング技術と概念](/network-plus/routing-technologies-concepts/) |
| 2.2 スイッチング技術と機能 | [イーサネットスイッチングの機能と設定 (英語)](https://simeononsecurity.com/network-plus/ethernet-switching-vlans-port-configurations-security/) |
| 2.3 無線機器と技術 | [ワイヤレスの標準と技術](/network-plus/network-plus-course-wireless-standards-technologies/)、[ワイヤレスセキュリティとIoTアクセス](/network-plus/network-plus-course-wireless-security-iot-access/) |
| 2.4 物理設備の設置 | [環境要因とセンサー (英語)](https://simeononsecurity.com/network-plus/environmental-factors-sensors-network-monitoring/)、[物理セキュリティとその重要性 (英語)](https://simeononsecurity.com/network-plus/network-plus-course-importance-of-physical-security/) |
| 3.1 組織のプロセスと手順 | [計画、手順、ポリシー (英語)](https://simeononsecurity.com/network-plus/network-plus-course-plans-procedures-policies/)、[文書化とポリシー (英語)](https://simeononsecurity.com/network-plus/network-plus-course-documentation-policies-network-management/)、[パッチとファームウェアの管理 (英語)](https://simeononsecurity.com/network-plus/network-plus-course-firmware-and-patch-management/) |
| 3.2 ネットワーク監視技術 | [性能の監視と管理 (英語)](https://simeononsecurity.com/network-plus/network-plus-course-performance-monitoring-management/)、[ネットワークログとロギング (英語)](https://simeononsecurity.com/network-plus/network-plus-course-understanding-importance-network-logs-logging/)、[ネットワークソフトウェアツールとコマンド](/network-plus/network-plus-course-network-software-tools-commands/) |
| 3.3 災害復旧の概念 | [ネットワークの可用性と回復力 (英語)](https://simeononsecurity.com/network-plus/network-availability-resilience-enhancement/)、[バックアップと復元 (英語)](https://simeononsecurity.com/network-plus/network-plus-course-backup-restore-network-stability-resilience/) |
| 3.4 IPv4 と IPv6 のネットワークサービス | [ネットワークサービス、接続オプション、アーキテクチャ](/network-plus/network-services-connectivity-options-architecture/)、[アドレス解決プロトコル（ARP）と近隣探索プロトコル](/network-plus/address-resolution-protocol-arp-neighbor-discovery-protocol-ndp/)、[ケーブル、コネクター、IPアドレス指定 (英語)](https://simeononsecurity.com/network-plus/cables-connectors-ip-addressing-guide/) |
| 3.5 ネットワークへのアクセス方法と管理方法 | [ネットワークの堅牢化技術 (英語)](https://simeononsecurity.com/network-plus/network-plus-course-network-hardening-techniques/)、[ワイヤレスセキュリティとIoTアクセス](/network-plus/network-plus-course-wireless-security-iot-access/)、[ネットワークソフトウェアツールとコマンド](/network-plus/network-plus-course-network-software-tools-commands/) |
| 4.1 ネットワークセキュリティの基礎 | [ネットワークの堅牢化技術 (英語)](https://simeononsecurity.com/network-plus/network-plus-course-network-hardening-techniques/)、[物理セキュリティとその重要性 (英語)](https://simeononsecurity.com/network-plus/network-plus-course-importance-of-physical-security/) |
| 4.2 ネットワーク攻撃と影響 | [ワイヤレスセキュリティとIoTアクセス](/network-plus/network-plus-course-wireless-security-iot-access/)、[ネットワークの堅牢化技術 (英語)](https://simeononsecurity.com/network-plus/network-plus-course-network-hardening-techniques/)、[一般的なネットワーク問題のトラブルシューティング (英語)](https://simeononsecurity.com/network-plus/network-plus-course-troubleshooting-general-networking-issues/) |
| 4.3 ネットワークのセキュリティ機能と防御策 | [ネットワークの堅牢化技術 (英語)](https://simeononsecurity.com/network-plus/network-plus-course-network-hardening-techniques/)、[パッチとファームウェアの管理 (英語)](https://simeononsecurity.com/network-plus/network-plus-course-firmware-and-patch-management/)、[ワイヤレスセキュリティとIoTアクセス](/network-plus/network-plus-course-wireless-security-iot-access/) |
| 5.1 トラブルシューティングの手法 | [ネットワークのトラブルシューティング手法](/network-plus/network-troubleshooting-methodology/) |
| 5.2 配線と物理インターフェースの問題 | [ケーブル接続の問題のトラブルシューティング (英語)](https://simeononsecurity.com/network-plus/network-plus-course-troubleshooting-cable-connectivity-issues/)、[ネットワークソフトウェアツールとコマンド](/network-plus/network-plus-course-network-software-tools-commands/) |
| 5.3 ネットワークサービスの問題 | [ネットワークサービス、接続オプション、アーキテクチャ](/network-plus/network-services-connectivity-options-architecture/)、[一般的なネットワーク問題のトラブルシューティング (英語)](https://simeononsecurity.com/network-plus/network-plus-course-troubleshooting-general-networking-issues/) |
| 5.4 性能の問題 | [性能の監視と管理 (英語)](https://simeononsecurity.com/network-plus/network-plus-course-performance-monitoring-management/)、[一般的なネットワーク問題のトラブルシューティング (英語)](https://simeononsecurity.com/network-plus/network-plus-course-troubleshooting-general-networking-issues/) |
| 5.5 適切なツールまたはプロトコル | [ネットワークソフトウェアツールとコマンド](/network-plus/network-plus-course-network-software-tools-commands/)、[ネットワークのトラブルシューティング手法](/network-plus/network-troubleshooting-methodology/) |

### 第 6.0 版の細目と追加レッスンの対応

公式文書第 6.0 版で次の項目を確認する際は、こちらのレッスンも参照してください。

| 目標の細目 | 該当するレッスン |
|---|---|
| 3.2 ポートミラーリングと SNMP のバージョン | [イーサネットスイッチングの機能と設定 (英語)](https://simeononsecurity.com/network-plus/ethernet-switching-vlans-port-configurations-security/)、[ネットワークの堅牢化技術 (英語)](https://simeononsecurity.com/network-plus/network-plus-course-network-hardening-techniques/) |
| 3.5 クライアントレス VPN、スプリットトンネル VPN、フルトンネル VPN、踏み台ホスト、帯域内管理と帯域外管理 | [ネットワークサービス、接続オプション、アーキテクチャ](/network-plus/network-services-connectivity-options-architecture/)、[ネットワークソフトウェアツールとコマンド](/network-plus/network-plus-course-network-software-tools-commands/) |
| 4.1 ハニーポットとデータの所在 | [検知と防止の手法 (英語)](https://simeononsecurity.com/network-plus/network-plus-course-detection-prevention-methods/)、[文書化とポリシー (英語)](https://simeononsecurity.com/network-plus/network-plus-course-documentation-policies-network-management/) |
| 4.2 VLAN ホッピング、廃棄物からの情報収集、肩越しののぞき見 | [検知と防止の手法 (英語)](https://simeononsecurity.com/network-plus/network-plus-course-detection-prevention-methods/)、[物理セキュリティとその重要性 (英語)](https://simeononsecurity.com/network-plus/network-plus-course-importance-of-physical-security/) |
| 5.4 無線ローミング | [ワイヤレスの標準と技術](/network-plus/network-plus-course-wireless-standards-technologies/) |
| 5.5 トーン発生器と可視光障害位置検出器 | [ケーブル接続の問題のトラブルシューティング (英語)](https://simeononsecurity.com/network-plus/network-plus-course-troubleshooting-cable-connectivity-issues/) |

## 模擬試験の範囲

リンク先の Network+ 問題集は現在 68 問です。このページのレッスンと対応表ではさらに多くのテーマを扱います。問題集だけでは N10-009 の全目標を網羅しているとは判断できません。公式の目標一覧をチェックリストに使い、学習済みとしたテーマごとに解答例か障害対応時の判断を記録してください。
