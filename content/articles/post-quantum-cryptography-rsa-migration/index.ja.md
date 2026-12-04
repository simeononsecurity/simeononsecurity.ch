---
title: "耐量子暗号とRSA:移行すべきものと導入を妨げる要因"
date: 2026-12-03
lastmod: 2026-12-03
toc: true
draft: false
description: "RSAとAESの量子リスクを比較し、RSA-2048への攻撃に関する推定を確認して、TLS、ベンダーサポート、FIPS 140-3を考慮した耐量子移行を計画します。"
genre: ["暗号技術", "サイバーセキュリティ"]
tags: ["耐量子暗号", "RSA", "ML-KEM", "ML-DSA", "TLS 1.3", "FIPS 140-3", "暗号移行"]
cover: "/img/cover/post-quantum-cryptography-rsa-migration.webp"
coverAlt: "半導体パッケージの横に、リングと点をつないだ格子を描いた編集用イラスト"
coverCaption: ""
---

**耐量子暗号（PQC）** は、十分な性能を持つ量子コンピューターが実用化されたときに数学的基盤を破られる公開鍵アルゴリズムを置き換えます。安全性の向上は、困難な数学問題を変更することで得られます。RSAは大きな整数の素因数分解の困難さに依存します。**ML-KEM**は耐量子鍵確立に関するNIST標準で、標準化されたパラメーターに対する実用的な攻撃が知られていない格子問題に依存します。AESのような現代の共通鍵暗号は別の役割を担い、設計の一部として引き続き使われます。[NISTの耐量子暗号概要](https://www.nist.gov/cybersecurity/what-post-quantum-cryptography) · [NIST移行ロードマップ](https://csrc.nist.gov/pubs/ir/8547/final)

**RSA-2048は理論上、脆弱です。2026年12月3日時点で、正しく生成されたRSA-2048モジュラスを破ったという公開検証済みの報告はありません。** 量子アルゴリズムは存在します。公開されているハードウェア実証は、完全な攻撃に必要な誤り訂正付き計算にはまだ遠く及びません。AIを活用した研究により、必要な作業量の推定がいくつか引き下げられました。適切なハードウェアが実現する前であっても、こうした進展を注視してください。[NIST移行ロードマップ](https://csrc.nist.gov/pubs/ir/8547/final) · [BSIの2026年12月評価](https://www.bsi.bund.de/DE/Service-Navi/Presse/Pressemitteilungen/Presse2026/261203_Umstieg_quantensichere_Kryptografie.html) · [AI支援によるRSA-2048回路の研究](https://arxiv.org/abs/2611.31158)

**今すぐ盗み、後で解読する価値のある情報を運ぶ接続**から始めてください。関連するすべてのネットワーク経路で鍵確立を更新し、その後、認証と署名を別々の計画で移行します。一部の導入では標準とソフトウェアサポートがすでに利用できます。アプリケーションが設定を隠している、片方のピアがグループをネゴシエートできない、または必要な**FIPS 140-3モジュール**にその操作の承認済みサービスがない場合に、障害が生じます。

## 要点

- **RSAと楕円曲線は同じ量子脆弱性を持ちます。** RSA鍵を大きくすると古典コンピューターに対する安全余裕は増しますが、素因数分解の問題は残ります。Shorのアルゴリズムは、一般的なDiffie-Hellman方式や楕円曲線方式を支える離散対数問題にも適用されます。
- **将来RSA-2048を破る場合にも時間がかかります。** 仮想的な一部のマシンに関する公開推定では数時間から数日まで幅があり、アーキテクチャとリソースの前提にも大きな差があります。AESには別の量子脅威があります。鍵探索を一般的に高速化する脅威です。
- **安全な接続は複数の暗号処理を行います。** TLS接続では、ハイブリッドML-KEM鍵確立、RSAまたはECDSA証明書、転送データ向けのAES-GCMを使う場合があります。それぞれ異なるセキュリティ上の問いに答えます。
- **FIPS 203とFIPS 140-3は異なる問いに答えます。** 前者はML-KEMを定義します。後者は特定の暗号モジュールに対する検証要件を扱います。検討中の正確なバージョン、プラットフォーム、モードで承認された操作を確認してください。
- **ネゴシエーションの実証データを使ってください。** ブラウザー、ロードバランサー、VPN、アプリケーション、サーバーがリリースノートでPQCをサポートしていても、両方のエンドポイントと選択されたアルゴリズムを確認するまでは、実際のセッションについてほとんど分かりません。
- **長期間維持する信頼を今すぐ保護してください。** 傍受された機密記録は保存されるため、優先度の高い短期課題です。ファームウェア、証明書ルート、成果物の署名も早く計画してください。検証鍵の交換には時間がかかります。

## 耐量子暗号がRSAより強い理由

### 困難な問題が変わる

RSAでは、大きな素数を掛け合わせたモジュラスを使います。古典コンピューターには、推奨サイズの適切に生成されたRSAモジュラスを因数分解する実用的な一般手法がありません。**暗号解析上意味のある量子コンピューター**（CRQC）は、現実の暗号パラメーターに対してShorのアルゴリズムを実行できるだけの信頼性の高い量子リソースを備えるコンピューターです。Shorのアルゴリズムは、該当する量子モデルで整数の素因数分解と離散対数を多項式時間で解きます。[NIST IR 8547、量子脆弱なアルゴリズム](https://nvlpubs.nist.gov/nistpubs/ir/2026/NIST.IR.8547.pdf)

RSA-2048から**RSA-3072**への移行は、古典コンピューターに対する安全余裕を高めます。NISTの鍵管理ガイダンスでは、これらのモジュラスサイズはそれぞれ約112ビット、128ビットの古典的なセキュリティ強度に対応します。どちらも素因数分解の前提を置き換えません。**ECDH、ECDSA、EdDSA**は公開鍵がずっと小さい楕円曲線を使いますが、Shorのアルゴリズムはその基礎となる離散対数問題にも適用されます。[NIST鍵管理ガイダンス](https://csrc.nist.gov/pubs/sp/800/57/pt1/r5/final) · [NIST IR 8547](https://csrc.nist.gov/pubs/ir/8547/final)

**ML-KEM**は基礎となる問題をModule Learning With Errorsに変更します。この名前は、小さな誤差を加えた構造化方程式の大規模な集合として考えると分かりやすくなります。公開データから隠れた情報を回復するには、RSAの素因数分解や楕円曲線の離散対数計算とは異なる問題を解く必要があります。**ML-DSA**も構造化格子を用いますが、別の暗号処理を担います。**SLH-DSA**はハッシュ関数から署名を構成し、異なる数学的系統から承認済みの署名方式を提供します。[FIPS 203](https://csrc.nist.gov/pubs/fips/203/final) · [FIPS 204](https://csrc.nist.gov/pubs/fips/204/final) · [FIPS 205](https://csrc.nist.gov/pubs/fips/205/final)

### 現在の量子プロセッサーが実証したこと

**物理量子ビット**は、ノイズの影響を受けるハードウェア要素です。**論理量子ビット**は複数の物理量子ビットに量子情報を符号化し、計算中に機械がエラーを検出して訂正できるようにします。重要な指標は、大規模計算の間に維持できる信頼性の高い論理演算の数です。単純な量子ビット数では、エラー率、対応演算、回路の完了に必要な時間が分かりません。[耐障害性のある中性原子量子計算に関するNIST研究](https://www.nist.gov/publications/fault-tolerant-neutral-atom-architecture-universal-quantum-computation)

2026年12月、Quantinuumの研究者はHelios上で**リアルタイムのエラー復号と普遍的な論理演算**を報告しました。8個の論理量子ビットを30個の物理量子ビットに符号化するコードを使っています。この実験は、小さな符号化ブロックで有用な演算を行いながらエラーを訂正する方法を示します。Shorの完全な実行には、必要な論理演算と誤り訂正を計算全体で維持できる、はるかに大規模なシステムが必要です。小さな整数や答えの分かっている回路の実験では、この能力は実証されません。[Quantinuumハードウェア報告](https://www.quantinuum.com/blog/quantinuum-demonstrates-real-time-decoding-with-universal-logic) · [実験論文](https://arxiv.org/abs/2612.02257)

### 量子コンピューターによるRSA-2048攻撃の所要時間

**多項式時間は、入力サイズに対して作業量がどのように増えるかを表します。** 特定の鍵サイズでは、機械は依然として大規模な回路を実行します。所要時間は、エラー訂正、論理演算、測定への応答の速度によって変わります。追加のハードウェアで一部の処理を並列化できます。同じ鍵サイズでも設計によって推定値は異なります。[Shorの素因数分解論文](https://arxiv.org/abs/quant-ph/9508027) · [GoogleによるRSA-2048リソース推定](https://research.google/pubs/how-to-factor-2048-bit-rsa-integers-with-less-than-a-million-noisy-qubits/)

| RSA-2048のモジュラス1個に対する公開推定 | モデル上の物理量子ビット数 | 推定実行時間 |
|---|---:|---:|
| Craig Gidney、Google Quantum AI、2025年 | ノイズのある量子ビット100万未満 | 1週間未満 |
| Pappalardoほか、2026年、コンパクトなcat量子ビット設計 | cat量子ビット約23,000個 | 3.14日 |
| Pappalardoほか、2026年、高速なcat量子ビット設計 | cat量子ビット約611,000個 | 1.25時間 |

これらは**提案されたマシンに必要なリソースの推定**です。どちらの研究も、エラー訂正サイクルを1マイクロ秒、制御反応時間を10マイクロ秒と想定しています。Gidneyは表面符号と0.1%のゲートエラー率を使います。記載されたcat量子ビット構成は、回路レベルの位相反転確率を0.05%とし、ビット反転がないと想定します。設計ごとの生の量子ビット数は同等の能力を示しません。推定値は、適切なハードウェアがあれば実行にどれくらいかかるかを示します。ハードウェアの完成時期は示しません。[Googleのリソース推定](https://research.google/pubs/how-to-factor-2048-bit-rsa-integers-with-less-than-a-million-noisy-qubits/) · [cat量子ビットのリソース推定](https://arxiv.org/abs/2610.37839v2)

**攻撃が1回成功すると、1つのモジュラスが対象になります。** 再利用されたRSA証明書の秘密鍵が回復されれば、同じ鍵に依存するすべてのシステムに影響します。独立して生成された他の鍵には別々の攻撃が必要です。また、過去の前方秘匿性を持つTLSセッションでは、それぞれ独自の一時鍵交換が使われます。共有証明書鍵や古いRSA鍵転送を棚卸しする際は、この違いを考慮してください。[NIST SP 800-56B Rev. 2](https://csrc.nist.gov/pubs/sp/800/56/b/r2/final) · [TLS 1.3、RFC 9846](https://www.rfc-editor.org/rfc/rfc9846.html)

### AESが暗号スタックに残る理由

**AES**は両者が共有する秘密鍵で大量のデータを保護します。Shorは、従来の公開鍵方式を支える素因数分解と離散対数を利用します。AESに対する一般的な量子脅威は**Groverのアルゴリズム**です。理想化された鍵探索では、`k`ビット鍵に必要な試行回数をおよそ`2^k`から`2^(k/2)`に減らします。これは二次の高速化です。探索コストは鍵長に対して引き続き指数関数的に増えます。[NIST AES標準](https://csrc.nist.gov/pubs/fips/197/final) · [Groverのアルゴリズムに関するNIST PQC FAQ](https://csrc.nist.gov/projects/post-quantum-cryptography/faqs)

| 共通鍵暗号 | 古典的な全数探索の試行回数の規模 | 理想化されたGrover探索の問い合わせ回数の規模 |
|---|---:|---:|
| AES-128 | `2^128` | `2^64` |
| AES-192 | `2^192` | `2^96` |
| AES-256 | `2^256` | `2^128` |

右列は、鍵がランダムに選ばれ、鍵を特定するのに十分な既知の平文と暗号文があるという前提での**理想化された量子問い合わせ数**です。実時間を見積もるには、可逆なAES回路とエラー訂正を伴う逐次反復を多数考慮してください。NISTは、大規模探索の並列化により、並列化した古典探索に対するGroverの優位性も小さくなると指摘しています。プロファイルがサポートまたは要求する場合、AES-256は鍵探索に対する余裕を増やします。[実用的な量子探索に関するNIST PQC FAQ](https://csrc.nist.gov/projects/post-quantum-cryptography/faqs) · [FIPS 197](https://csrc.nist.gov/pubs/fips/197/final)

**例:** AES-256で暗号化したアーカイブも、サービスによるAES鍵の保護方法に依存します。RSAでラップした鍵がアーカイブに含まれる場合、将来RSAが破られると鍵が露出し、通常のAES復号が可能になります。データ暗号は維持し、各経路で脆弱な**鍵交換または鍵ラップ**を優先して置き換えてください。[NIST SP 800-56B Rev. 2、RSA鍵転送](https://csrc.nist.gov/pubs/sp/800/56/b/r2/final)

| 暗号処理 | 現在の例 | 耐量子移行 |
|---|---|---|
| **セッション鍵の確立** | ECDHE、従来のDH、旧システムのRSA鍵転送 | ML-KEMまたはハイブリッド鍵確立をサポートする検証済みプロトコルを使用 |
| **IDまたは出所の証明** | RSA-PSS、ECDSA、EdDSA署名 | ML-DSAまたはSLH-DSAによる互換性のある署名と検証を計画 |
| **通信またはファイルの暗号化** | TLS向けAES-GCMなど適切なモードのAES | 適切な共通鍵暗号を維持し、鍵の確立方法と保管方法を保護 |

*まず脅威モデルを確認してください。代替方式を選ぶ前に、データまたは信頼判断を保護している公開鍵操作を特定します。*

{{< figure src="public-key-and-symmetric-roles.webp" alt="AESがアプリケーションデータを保護する前に、鍵確立とID検証が別々の操作として行われる様子を示す図" >}}

## 量子コンピューターの完成前に移行する理由

### 今収集し、後から解読する

暗号化された通信を今記録する第三者は、**暗号文と公開ハンドシェイクデータのコピー**を取得します。両者が従来型の公開鍵鍵確立だけを使用していた場合、記録されたハンドシェイクを狙う将来の量子攻撃により、元の通信が危険にさらされます。長期署名鍵が後に漏えいしても過去の通信を守るエフェメラルECDHEであっても、ネットワーク上に記録されたエフェメラル交換の安全性には依存します。サポートされている**ポスト量子ハイブリッドハンドシェイク**は、両方のピアが合意した区間でこの特定のリスクに対処します。[NIST移行ロードマップ](https://nvlpubs.nist.gov/nistpubs/ir/2026/NIST.IR.8547.pdf) · [RFC 9954](https://www.rfc-editor.org/rfc/rfc9954.html)

**説明用の例:** 研究機関が2026年に検査結果と関連記録を転送します。記録は**15年間**、2041年まで機密です。調達、置き換え、更新、展開テストに**4年**かかる場合、導入は2030年に完了します。

**データの機密保持期間と移行のリードタイム**の合計を、実用的な攻撃が登場するまでの不確かな期間と比べてください。調達に時間がかかり、データが長期にわたって機密であるほど、早く着手する価値が高まります。[NIST IR 8547、移行時期](https://nvlpubs.nist.gov/nistpubs/ir/2026/NIST.IR.8547.pdf)

| データまたは資産 | 最初に確認する質問 |
|---|---|
| **患者または研究の記録** | 傍受された転送から機密情報が漏れる状態はいつまで続きますか。 |
| **バックアップとエクスポート** | 保存済みAESデータ鍵を保護する公開鍵方式は何ですか。古いコピーを誰が持っていますか。 |
| **ファームウェアとブートの信頼** | 配備済みのデバイスは現在の署名ルートをいつまで受け入れ、新しいルートをどう取得しますか。 |
| **短期間だけ公開する情報** | 公開情報と同時に認証情報や認証済み管理通信を運ぶセッションはどれですか。 |

### 署名の期限は別に考える

**署名鍵**は完全性と出所を保護します。攻撃者が公開鍵から秘密署名操作を回復または模倣できると、脆弱な検証側が偽造ファームウェアイメージや証明書を受け入れるおそれがあります。10年間使うデバイスには、新しい検証アルゴリズムと信頼アンカーを導入する実用的な方法が必要です。ファームウェアに秘密情報が含まれなくても、現在の署名方式を検討してください。[NIST移行ロードマップ](https://nvlpubs.nist.gov/nistpubs/ir/2026/NIST.IR.8547.pdf) · [NSA耐量子暗号リソースハブ](https://www.nsa.gov/Cybersecurity/Post-Quantum-Cryptography-Resource-Hub/)

**具体例:** 配備済みの機器群は、最初のブートローダー段階に固定された鍵でファームウェアを検証します。ビルドサーバーに新しい署名者を登録すると次回の署名は変わりますが、機器群には互換性のある検証機能と信頼アンカーが必要です。古い署名者を無効にする前に、**検証機能の更新を設計してテストしてください**。署名済みの復旧パッケージを保管し、デバイスが複数回の更新を逃した場合も含めて、ダウングレード時の挙動を確認します。

{{< youtube id="TRp1TyHHvoI" title="AIは暗号を破ったのか?" enable="true" >}}

## NIST標準とそれぞれが置き換えるもの

**FIPS 203**は、モジュール格子に基づく**鍵カプセル化メカニズム**のML-KEMを規定します。一方が相手の公開カプセル化鍵を使って暗号文と共有秘密を作成します。相手は秘密デカプセル化鍵で同じ秘密を復元します。その後、認証済みプロトコルが共有情報から通信鍵を導出し、アプリケーションデータには共通鍵暗号を使います。[FIPS 203](https://csrc.nist.gov/pubs/fips/203/final) · [NIST SP 800-227、KEMに関する推奨](https://csrc.nist.gov/pubs/sp/800/227/final)

| ML-KEMパラメーターセット | カプセル化鍵 | 暗号文 |
|---|---:|---:|
| **ML-KEM-512** | 800バイト | 768バイト |
| **ML-KEM-768** | 1,184バイト | 1,088バイト |
| **ML-KEM-1024** | 1,568バイト | 1,568バイト |

*3つのセットすべてが32バイトの共有秘密を出力します。NIST IR 8547は、一般的な既定値としてML-KEM-768を推奨しています。契約または適用ポリシーが別のセットを要求する場合は、指定されたプロファイルに従ってください。*[FIPS 203、表3](https://nvlpubs.nist.gov/nistpubs/FIPS/NIST.FIPS.203.pdf) · [NIST IR 8547](https://nvlpubs.nist.gov/nistpubs/ir/2026/NIST.IR.8547.pdf)

**FIPS 204**は署名用のML-DSAを規定します。署名者が秘密鍵で署名を作成して公開し、検証者が公開鍵で署名対象のバイト列を確認します。**FIPS 205**はSLH-DSAを規定します。ハッシュベースの多様性を提供し、署名サイズは大きくなります。ポリシー、署名サイズ、署名と検証の性能、信頼モデル、実装の利用可能性を基に選択します。[FIPS 204](https://csrc.nist.gov/pubs/fips/204/final) · [FIPS 205](https://csrc.nist.gov/pubs/fips/205/final)

| ML-DSAパラメーターセット | 公開鍵 | 署名 |
|---|---:|---:|
| **ML-DSA-44** | 1,312バイト | 2,420バイト |
| **ML-DSA-65** | 1,952バイト | 3,309バイト |
| **ML-DSA-87** | 2,592バイト | 4,627バイト |

*これらは生の鍵と署名のサイズです。証明書とプロトコルのエンコードでさらに容量が必要です。*[FIPS 204、表2](https://nvlpubs.nist.gov/nistpubs/FIPS/NIST.FIPS.204.pdf) · [RFC 9881、ML-DSA証明書識別子](https://www.rfc-editor.org/rfc/rfc9881.html) · [RFC 9909、SLH-DSA証明書識別子](https://www.rfc-editor.org/rfc/rfc9909.html)

**アルゴリズムの多様性**は重要です。構造化格子に関する新しい結果が、導入済みの同一アルゴリズムファミリーの複数の方式に影響する可能性があります。NISTは、モジュール格子KEMの**HQC**をML-KEMの将来の代替候補として標準化するために選定しました。選定の発表は標準化への一段階です。実運用向けの調達では、公開済み標準とポリシー上許可された検証済みオプションを使用してください。[NISTによるHQC選定](https://www.nist.gov/news-events/news/2025/03/nist-selects-hqc-fifth-algorithm-post-quantum-encryption) · [NIST IR 8547](https://csrc.nist.gov/pubs/ir/8547/final)

## ハイブリッドTLS、SSH、VPNと証明書サポート

### ハイブリッドTLSが保護するもの

**RFC 10024**はTLS 1.3のハイブリッド鍵合意グループを3つ定義します。一般的に導入されている`X25519MLKEM768`は、エフェメラルX25519 Diffie-HellmanとML-KEM-768を組み合わせます。TLSはRFC 9954の構成を使って両方の秘密を取り込みます。1つの要素が破られても、もう一方が安全で、プロトコルと実装がそれぞれの前提を満たせば、意図した保護を維持できます。ハイブリッド接続のフォールバック方針もテストが必要です。X25519だけを選ぶ接続ではML-KEMの寄与がありません。[RFC 10024](https://www.rfc-editor.org/rfc/rfc10024.html) · [RFC 9954](https://www.rfc-editor.org/rfc/rfc9954.html) · [RFC 9794、ハイブリッド用語](https://www.rfc-editor.org/rfc/rfc9794.html)

**鍵確立と認証は別々にネゴシエートされます。** RSAベースの証明書を使うサービスでも、セッションの受動的な記録に対してハイブリッド鍵確立の効果が得られます。接続に介入する攻撃者やサーバーになりすます攻撃者を想定する場合、従来型のハンドシェイク署名または証明書チェーンも重要です。ネゴシエートされたグループ、ハンドシェイク署名、証明書チェーンは別の項目として記録してください。[TLS 1.3、RFC 9846](https://www.rfc-editor.org/rfc/rfc9846.html)

{{< figure src="tls-hybrid-key-share-bytes.webp" alt="32バイトのX25519シェアと、クライアントで1,216バイト、サーバーで1,120バイトのX25519MLKEM768シェアを比較する図" >}}

| TLS鍵交換グループ | クライアントシェア | サーバーシェア |
|---|---:|---:|
| **X25519** | 32バイト | 32バイト |
| **X25519MLKEM768** | 1,216バイト | 1,120バイト |
| **SecP256r1MLKEM768** | 1,249バイト | 1,153バイト |
| **SecP384r1MLKEM1024** | 1,665バイト | 1,665バイト |

*この比較では鍵シェアの生のペイロードサイズを使います。* X25519単独のシェアに比べ、ハイブリッドX25519は**クライアント側で1,184バイト**、**サーバー側で1,088バイト**増えます。拡張機能、追加の提示シェア、証明書チェーン、トランスポートヘッダーでも容量が増えます。[TLS 1.3鍵シェアのエンコード](https://www.rfc-editor.org/rfc/rfc9846.html) · [RFC 10024、ハイブリッドシェアのサイズ](https://www.rfc-editor.org/rfc/rfc10024.html)

### 導入を妨げる要因

**接続サイズと遅延**は別々に測定してください。大きなClientHelloが複数のTCPセグメントにまたがることがあります。QUICではアドレス検証前に、HelloのサイズとUDPデータグラムのサイズ、サーバーの増幅制限が相互に影響します。古いプロキシや検査機器は、大きなメッセージや未知のグループを正しく処理できない場合があります。通常のネットワークと制約のあるネットワークで、**成功率、ネゴシエートされたグループ、ハンドシェイク遅延、再試行、CPU使用率**を測ってください。シェアが大きくなっただけでは、往復コストも持続的なスループットも分かりません。[QUICトランスポート、RFC 9000](https://www.rfc-editor.org/rfc/rfc9000.html) · [QUIC向けTLS、RFC 9001](https://www.rfc-editor.org/rfc/rfc9001.html)

**完全なセッションと再開セッション**を別々にテストし、サービスが早期データを受け入れる場合は0-RTTも含めてください。早期データには、サーバーが新しいシェアを提供する前に事前共有鍵から導出した鍵を使います。ハイブリッドグループを用いる完全なハンドシェイクで、完全な接続をどの鍵交換が保護したか確認できます。対象範囲を評価するときは再開モードも別に確認してください。[TLS 1.3、完全なハンドシェイク、再開、0-RTT](https://www.rfc-editor.org/rfc/rfc9846.html)

**OpenSSL 3.5**ではML-KEM、ML-DSA、SLH-DSAがサポートされ、TLSの既定動作もハイブリッドグループを優先するよう変更されました。OpenSSLのリリースノートによると、デフォルトで`X25519MLKEM768`と`X25519`の両方を提示します。アプリケーション独自のライブラリを同梱する、グループ一覧を固定する、別のプロバイダーを読み込む、またはプロキシで接続を終端する場合があります。代表的な接続について、実行中のサービスの結果を確認してください。[OpenSSL 3.5リリースノート](https://www.openssl-library.org/news/openssl-3.5-notes/) · [OpenSSLのサポート対象グループのドキュメント](https://docs.openssl.org/3.5/man3/SSL_CTX_set1_curves/)

**ブラウザーのサポートはTLS導入の半分にすぎません。** Chrome 131では、ドラフト版Kyberハイブリッドから、TLSグループ識別子の異なる最終版ML-KEMに移行しました。2026年12月3日、MozillaはFirefoxが開始したTLSハンドシェイクの**52%で耐量子保護が有効**と報告し、サーバー側の導入の遅れを制約として挙げました。自分のサービスでハイブリッド鍵確立をネゴシエートするセッションの割合を測定してください。[ChromeのML-KEM移行](https://security.googleblog.com/2024/09/a-new-path-for-kyber-on-web.html) · [Mozillaの耐量子展開に関する更新](https://blog.mozilla.org/en/mozilla/post-quantum-transition/)

**OpenSSH 9.9**では`mlkem768x25519-sha256`が追加され、**10.0**ではデフォルトになりました。両方のピアに互換性のある設定が必要です。OpenSSH **10.1**は、選択された鍵交換が耐量子保護を提供しない場合、デフォルトで警告します。[OpenSSHの耐量子サポート](https://www.openssh.org/pq.html) · [RFC 10042、ハイブリッドSSH鍵交換の情報提供仕様](https://www.rfc-editor.org/rfc/rfc10042.html)

**SSHホスト認証とユーザー認証**も別々に確認してください。OpenSSH 10.6ではハイブリッド署名アルゴリズム`ssh-mldsa44-ed25519`が有効になり、10.6p2ではCA署名アルゴリズムとしての使用も許可されました。鍵交換だけを更新しても、既存のホストとユーザーの信頼設定はそのまま残ります。[OpenSSH 10.6および10.6p2のリリースノート](https://www.openssh.org/releasenotes.html#10.6p2)

**VPNの導入**では、正確なプロトコルとピアについて別々の確認が必要です。IKEv2は複数の鍵交換を行うフレームワークと、耐量子事前共有鍵を混合する別の拡張を備えます。これらのRFCはプロトコル機能を説明します。VPNが提供する選択肢は、ゲートウェイ、クライアント、プロビジョニング、選択アルゴリズム、ハードウェアオフロード、プラットフォーム固有の暗号モジュールによって決まります。[RFC 9370、IKEv2の複数鍵交換](https://www.rfc-editor.org/rfc/rfc9370.html) · [RFC 8784、IKEv2の耐量子事前共有鍵](https://www.rfc-editor.org/rfc/rfc8784.html)

{{< youtube id="lpC1oMiHrYw" title="NSAが暗号化について緊急警告を発表" enable="true" >}}

### 安全そうなエンドポイントの背後に従来方式の通信経路が隠れる場合

**例:** 福利厚生ポータルが、ブラウザーからCDNエッジまでハイブリッドTLSをネゴシエートします。CDNはブラウザー接続を終端し、その後ポータルのオリジンに新しい接続を開きます。エッジからオリジンへの接続が従来型ECDHEだけを使っていると、その通信を記録したデータは、攻撃者が必要な量子能力を得た場合に後から解読される危険があります。エッジとオリジンの設定を確認し、必要に応じてデータベース通信、バックアップ、その他の下流経路も対象にします。[CloudflareのオリジンTLS設定](https://developers.cloudflare.com/ssl/post-quantum-cryptography/pqc-to-origin/) · [TLS 1.3](https://www.rfc-editor.org/rfc/rfc9846.html)

{{< figure src="post-quantum-edge-to-origin.webp" alt="ブラウザーからエッジへのTLSとエッジからオリジンへのTLSを別々に示し、最初の経路だけがハイブリッド鍵確立をネゴシエートする図" >}}

### 証明書サポートには別の移行が必要

**X.509アルゴリズム識別子**を使うと、ソフトウェアは証明書のアルゴリズムをエンコードして認識できます。RFC 9881はML-DSAの識別子、RFC 9909はSLH-DSA、RFC 9935は鍵のカプセル化に使うML-KEM鍵の識別子を定義しています。識別子の公開は一要素にすぎません。発行ポリシー、信頼ストア、CAツール、依拠当事者、失効確認、テスト基盤、古いOSを使うクライアントによって、実際の導入範囲が決まります。新しい証明書プロファイルを必須にする前に、実際の環境全体で登録、更新、失効、復旧を実証してください。[RFC 9881](https://www.rfc-editor.org/rfc/rfc9881.html) · [RFC 9909](https://www.rfc-editor.org/rfc/rfc9909.html) · [RFC 9935](https://www.rfc-editor.org/rfc/rfc9935.html)

## FIPS 140-3の検証にソフトウェアサポートより時間がかかる理由

**FIPS 203は2024年8月に最終版になりました。** ライブラリのサポート、実装を対象とするモジュール検証証明書、承認済み設定での製品サポートは、それぞれ別の段階です。ポリシーですべて必要なら、最後に完了した段階が導入日を決めます。[FIPS 203](https://csrc.nist.gov/pubs/fips/203/final) · [FIPS 140-3](https://csrc.nist.gov/pubs/fips/140-3/final) · [NIST CMVP](https://csrc.nist.gov/projects/cryptographic-module-validation-program)

| 証拠 | 分かること |
|---|---|
| **FIPS 203、204、205** | NISTが標準化したアルゴリズムとパラメーターセット |
| **暗号アルゴリズム検証プログラム（CAVP）** | テスト済みのアルゴリズム実装が適用要件に準拠すること |
| **CMVPモジュール証明書** | 特定の暗号モジュールが、文書化された条件下でFIPS 140要件を満たしたこと |
| **ベンダー設定ガイドと実行時証拠** | 製品リリースがモジュールと連携し、承認済み設定で必要な操作を実行すること |

**モジュール境界**が違いの多くを説明します。ラボは特定のモジュールについて、役割、サービス、機密セキュリティパラメーターの管理、セルフテスト、運用環境などを調べます。Cryptographic Module Validation Programはラボの提出内容を審査します。証明書には注意事項が付く場合、特定のバージョンだけが対象になる場合、利用するアプリケーションが呼び出さないサービスが記載される場合があります。モジュールの**Security Policy**は導入条件を示し、ベンダーの統合ドキュメントは製品が条件をどう満たすか説明する必要があります。[NIST CAVP](https://csrc.nist.gov/projects/cryptographic-algorithm-validation-program) · [CMVP管理マニュアル](https://csrc.nist.gov/Projects/cryptographic-module-validation-program/cmvp-fips-140-3-management-manual)

**承認済みモードではハイブリッドグループ識別子が重要です。** RFC 10024では`X25519MLKEM768`の共有ML-KEM秘密が先に置かれます。`SecP256r1MLKEM768`と`SecP384r1MLKEM1024`では、ECDHE秘密が先です。RFCが説明する承認済みハイブリッド鍵導出では、最初の方式に認証済みの実装が必要です。モジュールのSecurity Policyと、組織が両方の要素に課す追加要件を確認してください。[RFC 10024、第5節](https://www.rfc-editor.org/rfc/rfc10024.html#section-5)

### 公開日付から分かること

**OpenSSL 3.5**は2025年4月にPQCサポートを出荷しました。NISTの**OpenSSL FIPS Provider 3.5.9証明書#5586**には、初回検証日として**2026年11月13日**が記載され、ML-KEM、ML-DSA、SLH-DSAの承認済みサービスが示されています。ライブラリの初回リリースとこのモジュール証明書の間は約19か月です。この期間の原因を特定するには、ベンダーの開発、ラボのテスト、CMVP審査にかかった時間を別々の証拠で確認する必要があります。[OpenSSL 3.5リリース発表](https://www.openssl-library.org/post/2025-04-08-openssl-35-final-release/) · [CMVP証明書#5586](https://csrc.nist.gov/projects/cryptographic-module-validation-program/certificate/5586) · [モジュールのSecurity Policy](https://csrc.nist.gov/CSRC/media/projects/cryptographic-module-validation-program/documents/security-policies/140sp5586.pdf)

**Sansec HSM Cryptographic Module、証明書#5503**の初回検証日は**2026年8月25日**で、これら3つのアルゴリズムファミリーに対する承認済み操作が記載されています。調達上の課題は、製品に必要な**正確な操作、統合、環境**を対象とする検証済みモジュールを見つけることです。たとえばHSMで承認済みの署名操作を行う場合でも、互換性のある認証局と十分なアプリケーションサポートが必要です。[CMVP証明書#5503](https://csrc.nist.gov/projects/cryptographic-module-validation-program/certificate/5503)

NISTは、条件を満たす古い申請に対して、証明書の有効期間を2年とし、定められたフォローアップ手順を設けた**期限付きの暫定検証プログラム**を利用しました。当初の申請期限は2024年1月1日より前、通知期限は2024年10月1日より前でした。2026年の新しいPQCモジュールには、適用されるCMVP規則に沿った現行の経路が必要です。実際の証明書または現在の状態、対象範囲の見込み、対象プラットフォームをベンダーに確認してください。[CMVPプログラム移行](https://csrc.nist.gov/projects/cryptographic-module-validation-program/programmatic-transitions) · [審査中のモジュール](https://csrc.nist.gov/projects/cryptographic-module-validation-program/modules-in-process/modules-in-process-list)

{{< figure src="pqc-module-to-production-dependencies.webp" alt="アルゴリズム標準、テスト済み実装、モジュール証明書、製品統合、ネゴシエートされた本番接続を結ぶ図" >}}

### 購入前にベンダーへ確認すること

1. **正確なビルドを特定します。** 製品ビルド、暗号モジュールのバージョン、証明書番号、Security Policyの対象プラットフォームを確認します。
2. **対象サービスを確認します。** ML-KEMのカプセル化とデカプセル化、選択したハイブリッドグループでの鍵確立、署名と検証をどの承認済み操作が対象とするか尋ねます。
3. **実行時の証拠を求めます。** 承認済みモードとネゴシエートされたグループをどう確認するか聞いてください。両方のエンドポイントと途中のTLS終端装置を確認します。
4. **注意事項を確認します。** エントロピー源、外部鍵、パラメーターセット、承認済み運用環境、更新に関する制限を確認します。
5. **遅延を計画します。** 必要な組み合わせが審査中なら、調達または導入の依存関係として追跡します。本番では要件に準拠した設定を使い、ポリシーが許す範囲で互換性テストを準備します。

**例:** 規制対象の顧客がゲートウェイにFIPS 140-3を要求します。ベンダーは別のモジュールビルドの証明書と、テストビルドでのハイブリッドネゴシエーションのスクリーンショットを示します。顧客に提供する**本番ビルド**の証明書とSecurity Policyを求め、承認済みモードで実際のハイブリッドサービスを確認してください。

## 2026年12月の政府期限が意味すること

**最終版NIST IR 8547**は、指定された量子脆弱な署名方式と鍵確立方式の非推奨化を**2030年より後**、NIST標準とガイドラインでの禁止を**2035年より後**に予定しています。優先度が高い連邦システムには、より早い目標も記載されています。これらの日付は、計画期限と標準移行の予定として扱ってください。量子攻撃がいつ実用化するかを予測するものではありません。[最終版NIST IR 8547](https://csrc.nist.gov/pubs/ir/8547/final)

**大統領令14412とOMB M-26-15**は、米国連邦政府により厳しい移行日程を定めています。大統領令は、連邦の高価値資産と影響の大きいシステムで、ポスト量子鍵確立を2030年**12月31日**まで、ポスト量子電子署名を2031年**12月31日**までに行うよう定めています。OMBメモランダムは対象システムでの移行を実施し、国家安全保障システムを対象外とします。調達または是正計画で日付を使う前に、適用される権限を確認してください。[大統領令14412](https://www.whitehouse.gov/presidential-actions/2026/06/securing-the-nation-against-advanced-cryptographic-attacks/) · [OMB M-26-15](https://www.whitehouse.gov/wp-content/uploads/2026/06/m-26-15-execution-of-the-migration-to-post-quantum-cryptography.pdf)

この命令の第6節は、NISTに対して2026年6月22日から180日以内に**検証を加速するためCMVPプロセスを改定**するよう指示しています。検証を速める指示が出ても、必要なモジュール証明書と製品構成が利用可能になるまではプロジェクトの依存関係は残ります。[大統領令14412、第6節](https://www.whitehouse.gov/presidential-actions/2026/06/securing-the-nation-against-advanced-cryptographic-attacks/)

**国家安全保障システム**は、対象用途に関するCNSA 2.0など、適用されるNSAおよびCNSSのガイダンスに従います。**2026年12月2日**、NSAはNSSの所有者、運用者、ベンダーに対し、移行を直ちに加速するよう求めました。ガイダンスでは暗号資産の棚卸し、TLSと信頼の依存関係、調達、検証済み製品、将来のアルゴリズム変更への対応を重視しています。その他の組織は、契約、規制、データの保存期間から期限を決めてください。[NSAの2026年12月勧告](https://www.nsa.gov/Press-Room/Press-Releases-Statements/Press-Release-View/Article/4662430/nsa-advises-immediate-transition-to-post-quantum-cryptography-to-protect-nation/) · [NSA PQCリソースハブ](https://www.nsa.gov/Cybersecurity/Post-Quantum-Cryptography-Resource-Hub/)

{{< youtube id="8cGDQRjm8xE" title="大手テクノロジー企業とNSAが暗号化に関する緊急警告" enable="true" >}}

## 最近の研究がより広いセキュリティに与える意味

### RSAの脅威に対するAIの変化

**AIは、研究者がより効率的な回路を探すのにすでに役立っています。** Li氏らの2026年11月のプレプリントは、Shorのアルゴリズムで使う量子算術の改良設計をLLMで探索しています。研究チームは、回路コストの算定に使う量子ゲートの一種であるToffoli演算を10億回未満に抑えるRSA-2048用回路を推定したと報告しています。研究では設計要素を検証し、論理演算量を見積もっています。回路全体の実行や実際のRSA-2048鍵の回復は報告していません。[Li氏ら、RSA-2048の量子コンパイル](https://arxiv.org/abs/2611.31158)

**AI支援研究は量子リソースの要件を減らす可能性も、古典的な近道の発見に役立つ可能性もあります。** 後者は量子コンピューターなしでも脅威を変えます。ドイツのBSIは12月3日の評価で、入手可能な情報に基づき、通常利用される暗号に直ちに広範な脅威があるとは判断しませんでした。一方、AI支援による数学の進歩が既存の移行日程を短縮する可能性を警告しました。RSAを破ったという主張を評価する際は、代表的な2,048ビットモジュラス、独立して検証された因数または妥当な同等の実証、明示されたコストを求めてください。低品質に生成された鍵や縮小したテストケースは、より限定的な問いに答えるものです。[BSIのリスク評価](https://www.bsi.bund.de/DE/Service-Navi/Presse/Pressemitteilungen/Presse2026/261203_Umstieg_quantensichere_Kryptografie.html)

他の暗号プリミティブにも同じ証拠の基準が適用されます。Anthropicは2026年7月、**AES-128の10ラウンド中7ラウンド**を対象にした改良攻撃を報告しました。完全なAES-128では10ラウンドすべてを使います。また英国NCSCは、格子問題に関する最近の理論研究によって標準化済みの**ML-KEMやML-DSAに実用上の脅威が生じたとは判断せず**、移行勧告を維持しました。本番判断を変更する前に、対象アルゴリズム、パラメーター、計算モデルを確認してください。[ラウンド数を減らしたAESに関するAnthropicの研究](https://www.anthropic.com/research/discovering-cryptographic-weaknesses) · [耐量子研究に対する英国NCSCの評価](https://www.ncsc.gov.uk/news/ncsc-statement-on-recent-post-quantum-cryptography-research)

### P = NPなら何が起こるか

**P vs. NPは古典計算に関する未解決問題です。** 大まかには、Pは多項式時間で解ける決定問題、NPは提案された解を多項式時間で検証できる決定問題を指します。素因数分解の決定問題は、ある数が指定された上限以下の自明でない因数を持つかを尋ねます。候補の因数は割り算で簡単に確認できます。この問いに「はい」か「いいえ」と効率的に答える方法があれば、上限を絞り込んで因数を見つけることもできます。[Clay Mathematics Institute、P vs. NP](https://www.claymath.org/millennium/p-vs-np/) · [Stephen Cookによる問題の正式な記述](https://www.claymath.org/wp-content/uploads/2022/06/pvsnp.pdf)

**実用的な構成的証明によってP = NPが示されれば、RSA以外にも影響が及びます。** 候補鍵は既知の平文と暗号文で簡単に検証できるため、一般的で効率的な探索は他の公開鍵暗号の前提と共通鍵も脅かします。多項式時間であることだけでは、一般的なパラメーターサイズでの実用的な処理時間は分かりません。P ≠ NPの証明は最悪ケースでの分離を示しても、効率的な素因数分解や特定の暗号問題への攻撃の可能性は残ります。量子によるRSAの脅威は、この古典的な問いを解かなくてもShorのアルゴリズムからすでに分かります。[Clay Mathematics Institute、P vs. NP](https://www.claymath.org/millennium/p-vs-np/) · [暗号の計算量に関するGoldreich](https://www.wisdom.weizmann.ac.il/~oded/PDF/cc-cry.pdf) · [Shorの原論文](https://arxiv.org/abs/quant-ph/9508027)

**セキュリティには組織の境界を越えた棚卸しが必要です。** 企業の取引はブラウザー、管理対象ゲートウェイ、サードパーティSaaS、ストレージを経由する場合があります。ブラウザー、管理サービス、ネットワーク機器は別々のスケジュールでリリースされます。各境界の担当者と証拠を記録し、取引先との契約に更新と置き換えの節目を含めてください。

**アルゴリズムアジリティは運用面で定義する必要があります。** 設定可能なアルゴリズム一覧は、新しいプリミティブが登場した際に役立ちます。ただし、安全に移行するにはコンピューティング容量、ライブラリ、信頼アンカー、監視、復旧手順も必要です。アジリティを**承認済みの新しいプロファイルをテスト、導入、測定し、ロールバックできる実証済みの能力**と定義してください。ポリシーで許可される場所に限って旧アルゴリズムを維持し、例外の廃止時期を記録します。導入実績の証拠がない機能フラグは、準備状況を示す弱い指標です。[NIST移行ロードマップ](https://csrc.nist.gov/pubs/ir/8547/final) · [NSA PQCリソースハブ](https://www.nsa.gov/Cybersecurity/Post-Quantum-Cryptography-Resource-Hub/)

**集中は緊急性を高めますが、急いで交換する必要はありません。** ハイブリッド鍵確立は予想外の脆弱性への露出を減らします。ハッシュベース署名などの独立した数学的方式は、ポリシーと製品の制約が許す範囲で選択肢を広げます。信頼に関わる複数の依存関係を同時に変更すると、停止リスクが高まります。検証済みのネットワーク経路と検証チェーンに沿って移行し、各例外の責任者を明確にしてください。[RFC 9954](https://www.rfc-editor.org/rfc/rfc9954.html) · [FIPS 205](https://csrc.nist.gov/pubs/fips/205/final)

{{< youtube id="1rQEGKjcVEM" title="銀行の暗号は破られていない! - Computerphile" enable="true" >}}

## 測定可能なチェックを含む導入計画

### 1. 暗号に関する判断を棚卸しする

**サポート対象の全エンドポイント、クライアント、プロトコル、暗号ライブラリ、証明書チェーン、署名者、鍵ストア、モジュール境界、データの保存期間**を記録してください。バッチエクスポート、サービスアカウント、オフラインバックアップ、デバイスの導入、災害復旧など、対話型トラフィック以外の処理も含めます。各経路で使用する暗号プロファイルの決定者を特定します。既定値を変更する前に初期ベースラインを集めてください。[NIST IR 8547](https://csrc.nist.gov/pubs/ir/8547/final) · [OMB M-26-15、棚卸しと移行のガイダンス](https://www.whitehouse.gov/wp-content/uploads/2026/06/m-26-15-execution-of-the-migration-to-post-quantum-cryptography.pdf)

### 2. 管理できる経路でハイブリッドの機密性を試す

**機密性が長く続くトラフィックと、自分が管理するエンドポイント**を持つサービスを1つ選びます。代表的なクライアントとサーバーが想定するグループをネゴシエートするか確認し、各TLS経路を調べます。旧式クライアント、帯域に制限のあるリンク、中継機器も同じテストに加えてください。グループ、成功率、ハンドシェイク時間のp95、失敗、復旧動作を記録します。測定内容とソフトウェアのバージョンを明記してください。必要なら承認済み設定も別にテストします。[RFC 10024](https://www.rfc-editor.org/rfc/rfc10024.html)

### 3. 信頼と署名を別々にテストする

証明書、ソフトウェア、ファームウェア、ブート、パッケージリポジトリー、内部署名記録の**署名者と検証者**を一覧にします。ステージング環境で、古いハードウェアやオフライン復旧ツールも含め、予定するすべての検証者に対して新しい署名をテストします。鍵、信頼アンカー、過去に署名したオブジェクトの移行計画を立てます。状態を持つハッシュベース署名では、該当する状態管理要件に従うか、ワークフローに合う承認済みの代替方式を使ってください。[NIST SP 800-208](https://csrc.nist.gov/pubs/sp/800/208/final) · [NIST IR 8547](https://nvlpubs.nist.gov/nistpubs/ir/2026/NIST.IR.8547.pdf)

### 4. サポートされないソフトウェアの終了計画を立てる

サポートがない依存関係ごとに、**担当者、ベンダーの節目、ポリシーへの影響、対象データ、置き換え日**を追跡します。各例外に期限と、終了を判断する測定可能な理由を設定してください。長期間使う製品の暗号境界がハードコードされている場合は、調達の優先事項です。

| 移行チェック | 集める証拠 |
|---|---|
| **相互運用性** | 必須の各ピアの組み合わせで、選択されたグループまたは署名を示すテスト結果 |
| **性能** | 変更前後の接続成功率、レイテンシp95、再試行、CPU、関連するトランスポート動作 |
| **コンプライアンス** | 有効な正確な証明書、Security Policy、サービス、運用環境、承認済みモードの結果 |
| **信頼の継続性** | 検証済みの登録、更新、失効、ファームウェア復旧、ロールバック動作 |
| **旧式の例外** | 指名された担当者、許可されたフォールバックプロファイル、範囲、廃止日 |

**次のステップ:** 最も長期間にわたり機密であるデータを運ぶネットワーク経路を選びます。各区間で有効な鍵確立グループを確認してください。経路が従来方式のままなら、最初の障害がピア、製品設定、プロトコル、検証要件のどれかを特定します。署名と信頼アンカーの移行は並行して計画してください。どちらも完了する前に、稼働中システムの証拠が必要です。

ハードウェアと計算モデルについては、[量子コンピューティングとサイバーセキュリティの概要](/articles/the-future-of-quantum-computing-in-cybersecurity/)を参照してください。

## 参考資料

### NIST標準、検証、移行ポリシー

- [FIPS 203、ML-KEM鍵カプセル化](https://csrc.nist.gov/pubs/fips/203/final)
- [FIPS 204、ML-DSA電子署名](https://csrc.nist.gov/pubs/fips/204/final)
- [FIPS 205、SLH-DSA電子署名](https://csrc.nist.gov/pubs/fips/205/final)
- [FIPS 140-3、暗号モジュールのセキュリティ要件](https://csrc.nist.gov/pubs/fips/140-3/final)
- [NIST SP 800-227、鍵カプセル化メカニズムの推奨](https://csrc.nist.gov/pubs/sp/800/227/final)
- [最終版NIST IR 8547、耐量子暗号標準への移行](https://csrc.nist.gov/pubs/ir/8547/final)
- [NIST CMVP検証済みモジュール検索](https://csrc.nist.gov/projects/cryptographic-module-validation-program/validated-modules/search)
- [大統領令14412、高度な暗号攻撃から国を守る](https://www.whitehouse.gov/presidential-actions/2026/06/securing-the-nation-against-advanced-cryptographic-attacks/)
- [OMB M-26-15、耐量子暗号への移行実施](https://www.whitehouse.gov/wp-content/uploads/2026/06/m-26-15-execution-of-the-migration-to-post-quantum-cryptography.pdf)

### インターネット標準

- [RFC 9846、TLS 1.3](https://www.rfc-editor.org/rfc/rfc9846.html)
- [RFC 9954、TLS 1.3でのハイブリッド鍵交換](https://www.rfc-editor.org/rfc/rfc9954.html)
- [RFC 10024、耐量子方式と従来方式のハイブリッドTLSグループ](https://www.rfc-editor.org/rfc/rfc10024.html)
- [RFC 10042、ML-KEMと従来方式によるハイブリッドSSH鍵交換](https://www.rfc-editor.org/rfc/rfc10042.html)
- [RFC 9881、X.509におけるML-DSA](https://www.rfc-editor.org/rfc/rfc9881.html)
- [RFC 9909、X.509におけるSLH-DSA](https://www.rfc-editor.org/rfc/rfc9909.html)
- [RFC 9935、X.509におけるML-KEM](https://www.rfc-editor.org/rfc/rfc9935.html)

### 量子ハードウェアと暗号解析

- [素因数分解と離散対数のためのShorの多項式時間量子アルゴリズム](https://arxiv.org/abs/quant-ph/9508027)
- [RSA-2048の素因数分解に関するGidneyの推定](https://research.google/pubs/how-to-factor-2048-bit-rsa-integers-with-less-than-a-million-noisy-qubits/)
- [Pappalardoほか、cat量子ビットによるRSA-2048のリソース推定](https://arxiv.org/abs/2610.37839v2)
- [Brownほか、量子プロセッサーのリアルタイムエラー復号](https://arxiv.org/abs/2612.02257)
- [Liほか、RSA-2048素因数分解のAI支援コンパイル](https://arxiv.org/abs/2611.31158)
- [Clay Mathematics Institute、P vs. NP](https://www.claymath.org/millennium/p-vs-np/)

### 関連動画

- [AIは暗号を破ったのか?](https://www.youtube.com/watch?v=TRp1TyHHvoI)
- [大手テクノロジー企業とNSAが暗号化について緊急警告:「絶対に無視するな」](https://www.youtube.com/watch?v=8cGDQRjm8xE)
- [NSAが暗号化について緊急警告を発表…](https://www.youtube.com/watch?v=lpC1oMiHrYw)
- [銀行の暗号は破られていない! - Computerphile](https://www.youtube.com/watch?v=1rQEGKjcVEM)
