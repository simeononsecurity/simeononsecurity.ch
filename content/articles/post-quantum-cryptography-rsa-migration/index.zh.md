---
title: "后量子密码学与 RSA：需要迁移什么，哪些因素仍会阻碍部署"
date: 2026-12-03
lastmod: 2026-12-03
toc: true
draft: false
description: "比较 RSA 和 AES 面临的量子风险，了解 RSA-2048 攻击估算，并围绕 TLS、供应商支持和 FIPS 140-3 规划后量子迁移。"
genre: ["密码学", "网络安全"]
tags: ["后量子密码学", "RSA", "ML-KEM", "ML-DSA", "TLS 1.3", "FIPS 140-3", "密码迁移"]
cover: "/img/cover/post-quantum-cryptography-rsa-migration.webp"
coverAlt: "环形结构和相连点阵旁边的半导体封装编辑插图"
coverCaption: ""
---

**后量子密码学（PQC）** 会替换那些数学基础可能被足够强大的量子计算机破解的公钥算法。安全性提升来自困难问题的改变。RSA依赖于分解大整数的难度。**ML-KEM**是 NIST 的后量子密钥建立标准，它依赖一种格问题，在标准参数下目前没有已知的实用攻击。AES 等现代对称加密承担不同的任务，仍会保留在设计中。[NIST 后量子密码学概述](https://www.nist.gov/cybersecurity/what-post-quantum-cryptography) · [NIST 迁移路线图](https://csrc.nist.gov/pubs/ir/8547/final)

**RSA-2048 在理论上易受攻击。截至 2026 年 12 月 3 日，尚无公开验证的案例能破解正确生成的 RSA-2048 模数**。量子算法已经存在。公开硬件演示距离完整攻击所需的纠错计算仍相差甚远。AI 辅助研究降低了部分工作量估算。即使合适的硬件尚未出现，这些进展也值得关注。[NIST 迁移路线图](https://csrc.nist.gov/pubs/ir/8547/final) · [BSI 2026 年 12 月评估](https://www.bsi.bund.de/DE/Service-Navi/Presse/Pressemitteilungen/Presse2026/261203_Umstieg_quantensichere_Kryptografie.html) · [AI 辅助 RSA-2048 电路研究](https://arxiv.org/abs/2611.31158)

先从**那些承载着值得现在窃取、以后解密的信息的连接**入手。升级每个相关网络链路上的密钥建立，再分别迁移身份验证和签名。部分部署已经有标准和软件支持。问题通常出现在应用隐藏了设置、其中一端无法协商该组算法，或所需的 **FIPS 140-3 模块**没有获批的相关服务时。

## 要点

- **RSA 和椭圆曲线有相同的量子弱点**。更大的 RSA 密钥能提高经典安全余量，但仍依赖整数分解问题。Shor 算法也适用于常见 Diffie-Hellman 和椭圆曲线方案背后的离散对数问题。
- **未来破解 RSA-2048 仍需时间**。对部分假想机器的已发表估算从数小时到数天不等，架构和资源假设差异很大。AES 面临另一种量子威胁，即对密钥搜索的一般性加速。
- **安全连接承担多项密码学任务**。TLS 连接可能使用混合 ML-KEM 密钥建立、RSA 或 ECDSA 证书，以及用于传输数据的 AES-GCM。每项选择回答不同的安全问题。
- **FIPS 203 和 FIPS 140-3 回答不同问题**。前者定义 ML-KEM。后者涵盖特定密码模块的验证要求。请确认所考虑的确切版本、平台和模式中哪些操作获批。
- **以协商结果为证据**。浏览器、负载均衡器、VPN、应用或服务器的发行说明称其支持 PQC，并不能说明会话采用了什么。请检查两端和所选算法。
- **现在保护长期信任**。机密记录是近期优先事项，因为截获的数据会长期留存。固件、证书根和制品签名也需尽早规划，因为替换验证密钥需要时间。

## 为什么后量子密码学比 RSA 更强？

### 困难问题发生变化

RSA 使用由大素数相乘得到的模数。对于达到推荐长度且正确生成的 RSA 模数，经典计算机没有实用的通用分解方法。**密码分析相关量子计算机**有时简称 CRQC，它将拥有足够可靠的量子资源，能够针对真实密码参数运行 Shor 算法。在相关量子模型中，Shor 算法能以多项式时间求解整数分解和离散对数。[NIST IR 8547，量子易受攻击的算法](https://nvlpubs.nist.gov/nistpubs/ir/2026/NIST.IR.8547.pdf)

从 RSA-2048 转为 **RSA-3072** 能提高经典安全余量。NIST 密钥管理指南将这两种模数长度分别对应到约 112 位和 128 位经典安全强度。这两种变化都没有替换整数分解假设。**ECDH、ECDSA 和 EdDSA**使用公钥小得多的椭圆曲线，但 Shor 算法同样适用于其底层离散对数问题。[NIST 密钥管理指南](https://csrc.nist.gov/pubs/sp/800/57/pt1/r5/final) · [NIST IR 8547](https://csrc.nist.gov/pubs/ir/8547/final)

**ML-KEM**将底层问题改为 Module Learning With Errors。可以把这个名称想成许多带有少量误差的结构化方程。要从公开数据恢复隐藏信息，必须求解不同于 RSA 分解或椭圆曲线离散对数的另一类问题。**ML-DSA**也基于结构化格，但承担不同的密码学任务。**SLH-DSA**基于哈希函数构造签名，提供来自另一数学体系的获批签名替代方案。[FIPS 203](https://csrc.nist.gov/pubs/fips/203/final) · [FIPS 204](https://csrc.nist.gov/pubs/fips/204/final) · [FIPS 205](https://csrc.nist.gov/pubs/fips/205/final)

### 现今量子处理器已经展示了什么

**物理量子比特**是易受噪声影响的硬件元件。**逻辑量子比特**将量子信息编码到多个物理量子比特中，使机器能在运行期间检测并纠正错误。重要指标是机器在大型计算中能维持多少可靠的逻辑操作。原始量子比特数量没有体现错误率、支持的操作，也没有体现完成电路所需的时间。[NIST 关于容错中性原子计算的研究](https://www.nist.gov/publications/fault-tolerant-neutral-atom-architecture-universal-quantum-computation)

2026 年 12 月，Quantinuum 研究人员报告称，他们在 Helios 上实现了**实时错误解码和通用逻辑操作**，采用的编码可用 30 个物理量子比特编码 8 个逻辑量子比特。该实验展示了如何在小型编码区块上执行有用操作时纠正错误。完整规模的 Shor 运行需要大得多的系统，能够在整个计算期间持续执行所需逻辑操作和错误纠正。对小整数或答案已知电路的实验并不能证明具备这种能力。[Quantinuum 硬件报告](https://www.quantinuum.com/blog/quantinuum-demonstrates-real-time-decoding-with-universal-logic) · [实验论文](https://arxiv.org/abs/2612.02257)

### 量子攻击 RSA-2048 要多久？

**多项式时间描述工作量如何随输入规模增长**。即使密钥长度固定，机器仍要运行大型电路。运行时间取决于纠错速度、逻辑操作速度以及对测量结果的响应速度。额外硬件可让设计并行处理部分工作。不同设计对相同密钥长度会得出不同估算。[Shor 的分解论文](https://arxiv.org/abs/quant-ph/9508027) · [Google 对 RSA-2048 的资源估算](https://research.google/pubs/how-to-factor-2048-bit-rsa-integers-with-less-than-a-million-noisy-qubits/)

| 对一个 RSA-2048 模数的已发表估算 | 建模的物理量子比特 | 预计运行时间 |
|---|---:|---:|
| Craig Gidney，Google Quantum AI，2025 | 少于 100 万个有噪量子比特 | 少于 1 周 |
| Pappalardo 等人，2026，紧凑型 cat 量子比特设计 | 约 23,000 个 cat 量子比特 | 3.14 天 |
| Pappalardo 等人，2026，更快的 cat 量子比特设计 | 约 611,000 个 cat 量子比特 | 1.25 小时 |

这些是**拟议机器的资源估算**。两项研究都假设纠错周期为 1 微秒，控制响应时间为 10 微秒。Gidney 使用表面码和 0.1% 的门错误率。所列 cat 量子比特配置假设电路级相位翻转概率为 0.05%，且没有比特翻转。不同设计的原始量子比特数不能衡量等效能力。这些估算讨论的是合适硬件出现后一次运行可能需要多长时间，并不预测这种硬件何时就绪。[Google 资源估算](https://research.google/pubs/how-to-factor-2048-bit-rsa-integers-with-less-than-a-million-noisy-qubits/) · [Cat 量子比特资源估算](https://arxiv.org/abs/2610.37839v2)

**一次成功运行针对一个模数**。恢复重复使用的 RSA 证书私钥，会影响所有依赖同一密钥的系统。其他独立生成的密钥仍需分别攻击。先前采用前向保密的 TLS 会话有自己的临时密钥交换。在清点共享证书密钥和旧 RSA 密钥传输时，这一区别很重要。[NIST SP 800-56B Rev. 2](https://csrc.nist.gov/pubs/sp/800/56/b/r2/final) · [TLS 1.3，RFC 9846](https://www.rfc-editor.org/rfc/rfc9846.html)

### 为什么 AES 仍保留在密码体系中

**AES**使用双方共享的秘密密钥保护大量数据。Shor 算法利用整数分解和离散对数，也就是传统公钥方案背后的数学问题。AES 面临的一般量子威胁是 **Grover 算法**，对于 `k` 位密钥，它会把理想化密钥搜索的尝试次数从大约 `2^k` 降到 `2^(k/2)`。这属于平方级加速。搜索成本仍会随密钥长度呈指数增长。[NIST AES 标准](https://csrc.nist.gov/pubs/fips/197/final) · [NIST 关于 Grover 算法的 PQC 常见问题](https://csrc.nist.gov/projects/post-quantum-cryptography/faqs)

| 对称密码 | 经典穷举搜索，尝试次数级别 | 理想化 Grover 搜索，查询次数级别 |
|---|---:|---:|
| AES-128 | `2^128` | `2^64` |
| AES-192 | `2^192` | `2^96` |
| AES-256 | `2^256` | `2^128` |

右栏统计的是**理想化量子查询**，假设密钥随机选取，并且有足够的已知明文和密文识别它。若要估算实际用时，还需考虑可逆 AES 电路、许多次连续迭代和错误纠正。NIST 还指出，大规模并行搜索会降低 Grover 算法相对于并行经典搜索的优势。在配置允许或要求的情况下，AES-256 为密钥搜索提供更大余量。[NIST 关于实用量子搜索的 PQC 常见问题](https://csrc.nist.gov/projects/post-quantum-cryptography/faqs) · [FIPS 197](https://csrc.nist.gov/pubs/fips/197/final)

**示例：**使用 AES-256 加密的归档仍取决于服务如何保护 AES 密钥。如果归档包含 RSA 封装的密钥，未来破解 RSA 可能暴露该密钥，进而允许正常解密 AES 数据。保留数据加密算法，并优先处理各路径上易受攻击的**密钥交换或封装**。[NIST SP 800-56B Rev. 2，RSA 密钥传输](https://csrc.nist.gov/pubs/sp/800/56/b/r2/final)

| 密码学任务 | 当前示例 | 后量子迁移 |
|---|---|---|
| **建立会话密钥** | ECDHE、传统 DH，或旧系统中的 RSA 密钥传输 | 使用经过审查且支持 ML-KEM 或混合密钥建立的协议 |
| **证明身份或来源** | RSA-PSS、ECDSA 或 EdDSA 签名 | 规划兼容 ML-DSA 或 SLH-DSA 的签名与验证 |
| **加密流量或文件** | 使用合适模式的 AES，例如 TLS 中的 AES-GCM | 保留合适的对称加密，并保护密钥的建立与存储方式 |

*先建立威胁模型。选择替代方案前，先找出保护数据或信任决策的公钥操作。*

{{< figure src="public-key-and-symmetric-roles.webp" alt="图示表明，在 AES 保护应用数据之前，密钥建立和身份验证是两个独立操作" >}}

## 为什么要在量子计算机就绪前迁移？

### 现在窃取，以后解密

今天记录加密通信的第三方会得到**密文和公开握手数据的副本**。如果通信双方只使用传统公钥密钥建立方式，未来针对已记录握手的量子攻击就会威胁其底层流量。即使临时 ECDHE 能防范长期签名密钥日后泄露并提供前向保密，它仍取决于线上记录的临时密钥交换是否安全。在双方协商的链路上，受支持的**后量子混合握手**能应对这一特定风险。[NIST 迁移路线图](https://nvlpubs.nist.gov/nistpubs/ir/2026/NIST.IR.8547.pdf) · [RFC 9954](https://www.rfc-editor.org/rfc/rfc9954.html)

**举例说明**：某研究机构在 2026 年传输检测结果和辅助记录。这些记录会在 **15 年内**保持敏感，直到 2041 年。如果采购、替换、更新和上线测试需要 **4 年**，部署将于 2030 年完成。

将**数据保密期限加上迁移准备时间**与实用攻击出现时间的不确定性比较。采购周期漫长、数据保密期较长，两者都说明越早启动越有价值。[NIST IR 8547，迁移时间安排](https://nvlpubs.nist.gov/nistpubs/ir/2026/NIST.IR.8547.pdf)

| 数据或资产 | 首先要问的问题 |
|---|---|
| **患者或研究记录** | 被记录的传输还会在多长时间内泄露敏感信息？ |
| **备份和导出数据** | 哪种公钥机制保护已存储的 AES 数据密钥，谁保留了旧副本？ |
| **固件和启动信任** | 已部署设备会继续接受当前签名根多久，如何获取新的签名根？ |
| **短期公开内容** | 哪个会话会在公开材料旁传输凭据或经过身份验证的管理流量？ |

### 签名有不同的期限

**签名密钥**保护完整性和来源。一旦攻击者有了实用方法，能从公钥恢复或模拟私钥签名操作，易受攻击的验证器就可能接受伪造的固件映像或证书。计划部署十年的设备需要切实可行的途径来安装新验证算法和信任锚。即使固件不含私密数据，也应尽早处理当前的固件签名。[NIST 迁移路线图](https://nvlpubs.nist.gov/nistpubs/ir/2026/NIST.IR.8547.pdf) · [NSA 后量子资源中心](https://www.nsa.gov/Cybersecurity/Post-Quantum-Cryptography-Resource-Hub/)

**分步示例**：一组设备使用固定在第一阶段引导加载程序中的密钥验证固件。在构建服务器上安装新的签名器会改变后续签名，但设备端仍需要兼容的验证器和信任锚。应在关闭旧签名器前，**先设计并测试验证器更新**。保留经过签名的恢复包，并检查降级行为，包括设备错过多个更新周期后的情况。

{{< youtube id="TRp1TyHHvoI" title="Did AI Just Crack Encryption?" enable="true" >}}

## NIST 标准及其替代对象

**FIPS 203**规定了 ML-KEM，这是一种基于模格的**密钥封装机制**。一方使用对端的公钥封装密钥，生成密文和共享密钥。对端使用私有解封装密钥恢复相同的密钥。经过身份验证的协议随后从共享材料派生流量密钥，并使用对称加密保护应用数据。[FIPS 203](https://csrc.nist.gov/pubs/fips/203/final) · [NIST SP 800-227，KEM 建议](https://csrc.nist.gov/pubs/sp/800/227/final)

| ML-KEM 参数集 | 封装密钥 | 密文 |
|---|---:|---:|
| **ML-KEM-512** | 800 字节 | 768 字节 |
| **ML-KEM-768** | 1,184 字节 | 1,088 字节 |
| **ML-KEM-1024** | 1,568 字节 | 1,568 字节 |

*三个参数集都会输出 32 字节共享密钥。NIST 在 IR 8547 中建议将 ML-KEM-768 作为通用默认值。如果合同或适用政策要求其他参数集，请遵循指定配置。*[FIPS 203，表 3](https://nvlpubs.nist.gov/nistpubs/FIPS/NIST.FIPS.203.pdf) · [NIST IR 8547](https://nvlpubs.nist.gov/nistpubs/ir/2026/NIST.IR.8547.pdf)

**FIPS 204**规定了用于签名的 ML-DSA。签名方使用私钥创建并发布签名。验证方使用公钥检查已签名字节。**FIPS 205**规定了 SLH-DSA，它提供基于哈希的算法多样性，但签名更大。请根据政策、签名大小、签名和验证性能、信任模型以及实现可用性进行选择。[FIPS 204](https://csrc.nist.gov/pubs/fips/204/final) · [FIPS 205](https://csrc.nist.gov/pubs/fips/205/final)

| ML-DSA 参数集 | 公钥 | 签名 |
|---|---:|---:|
| **ML-DSA-44** | 1,312 字节 | 2,420 字节 |
| **ML-DSA-65** | 1,952 字节 | 3,309 字节 |
| **ML-DSA-87** | 2,592 字节 | 4,627 字节 |

*这些大小仅涵盖原始密钥和签名。证书与协议编码还会增加字节数。*[FIPS 204，表 2](https://nvlpubs.nist.gov/nistpubs/FIPS/NIST.FIPS.204.pdf) · [RFC 9881，ML-DSA 证书标识符](https://www.rfc-editor.org/rfc/rfc9881.html) · [RFC 9909，SLH-DSA 证书标识符](https://www.rfc-editor.org/rfc/rfc9909.html)

**算法多样性**很重要，因为针对结构化格的新结果可能影响已部署算法家族中的多个成员。NIST 选中基于编码的 KEM **HQC**，将其标准化为 ML-KEM 的未来替代方案。宣布入选只是迈向标准的一步。生产采购应使用已发布的标准以及政策允许的经过验证的选项。[NIST 选择 HQC](https://www.nist.gov/news-events/news/2025/03/nist-selects-hqc-fifth-algorithm-post-quantum-encryption) · [NIST IR 8547](https://csrc.nist.gov/pubs/ir/8547/final)

## 混合 TLS、SSH、VPN 和证书支持

### 混合 TLS 保护什么

**RFC 10024**为 TLS 1.3 定义了三个混合密钥协商组。常见的 `X25519MLKEM768` 将临时 X25519 Diffie-Hellman 与 ML-KEM-768 结合起来。TLS 按照 RFC 9954 描述的构造合并两个密钥。只要其中一个组件仍然安全，且协议与实现满足各自假设，即使另一组件失效，预期保护仍然有效。仍需测试混合回退策略。仅选择 X25519 的连接没有 ML-KEM 的贡献。[RFC 10024](https://www.rfc-editor.org/rfc/rfc10024.html) · [RFC 9954](https://www.rfc-editor.org/rfc/rfc9954.html) · [RFC 9794，混合术语](https://www.rfc-editor.org/rfc/rfc9794.html)

**密钥建立与身份验证分别协商**。使用 RSA 证书的服务仍能通过混合密钥建立，抵御对会话的被动记录。评估未来主动与连接交互或冒充服务器的攻击者时，经典握手签名或证书链仍然重要。请分别记录协商组、握手签名和证书链。[TLS 1.3，RFC 9846](https://www.rfc-editor.org/rfc/rfc9846.html)

{{< figure src="tls-hybrid-key-share-bytes.webp" alt="图表比较 32 字节的 X25519 share 与 X25519MLKEM768 share，后者客户端为 1,216 字节，服务器为 1,120 字节" >}}

| TLS 密钥交换组 | 客户端 share | 服务器 share |
|---|---:|---:|
| **X25519** | 32 字节 | 32 字节 |
| **X25519MLKEM768** | 1,216 字节 | 1,120 字节 |
| **SecP256r1MLKEM768** | 1,249 字节 | 1,153 字节 |
| **SecP384r1MLKEM1024** | 1,665 字节 | 1,665 字节 |

*比较采用原始密钥份额负载长度。*与单独的 X25519 share 相比，X25519 混合方案的客户端多 **1,184 字节**，服务器多 **1,088 字节**。扩展、额外提供的 share、证书链和传输头还会增加开销。[TLS 1.3 密钥份额编码](https://www.rfc-editor.org/rfc/rfc9846.html) · [RFC 10024，混合份额大小](https://www.rfc-editor.org/rfc/rfc10024.html)

### 部署会在哪里受阻

**连接大小和延迟**需要分别测量。较大的 ClientHello 有时会跨越多个 TCP 段。在 QUIC 中，hello 大小会与 UDP 数据报大小以及地址验证前的服务器放大限制相互影响。旧代理或检查设备可能无法正确处理较大的消息或不熟悉的算法组。在普通和受限链路上测量**成功率、协商组、握手延迟、重试次数和 CPU**。share 更大并不能单独说明往返开销或持续吞吐量。[QUIC 传输，RFC 9000](https://www.rfc-editor.org/rfc/rfc9000.html) · [QUIC 的 TLS，RFC 9001](https://www.rfc-editor.org/rfc/rfc9001.html)

分别测试**完整会话和恢复会话**。如果服务接受早期数据，也要测试 0-RTT。服务器提供新的 share 之前，早期数据会使用从预共享密钥派生的密钥。采用混合算法组的完整握手能说明完整握手受到哪种交换保护。统计覆盖范围时要单独检查会话恢复模式。[TLS 1.3，完整握手、恢复和 0-RTT](https://www.rfc-editor.org/rfc/rfc9846.html)

**OpenSSL 3.5** 增加了 ML-KEM、ML-DSA 和 SLH-DSA 支持，并改变 TLS 默认行为，优先使用混合组。OpenSSL 发行说明称，默认会同时提供 `X25519MLKEM768` 和 `X25519`。应用可能自带库、固定算法组列表、加载不同 provider，或在代理处终止连接。请检查代表性连接中运行服务的实际结果。[OpenSSL 3.5 发行说明](https://www.openssl-library.org/news/openssl-3.5-notes/) · [OpenSSL 支持组文档](https://docs.openssl.org/3.5/man3/SSL_CTX_set1_curves/)

**浏览器支持只是 TLS 部署的一半**。Chrome 131 从草案版 Kyber 混合方案迁移到最终 ML-KEM 版本，TLS 算法组标识符也随之改变。2026 年 12 月 3 日，Mozilla 报告称，Firefox 发起的 **52% TLS 握手**获得后量子保护，并指出服务器采用有限是一个制约因素。请测量自己服务上协商混合密钥建立的会话比例。[Chrome 迁移至 ML-KEM](https://security.googleblog.com/2024/09/a-new-path-for-kyber-on-web.html) · [Mozilla 后量子迁移更新](https://blog.mozilla.org/en/mozilla/post-quantum-transition/)

**OpenSSH 9.9** 增加了 `mlkem768x25519-sha256`，**10.0** 将其设为默认选项。两个端点仍需兼容配置。如果选定的密钥交换没有后量子保护，OpenSSH **10.1** 默认会发出警告。[OpenSSH 后量子支持](https://www.openssh.org/pq.html) · [RFC 10042，混合 SSH 密钥交换信息规范](https://www.rfc-editor.org/rfc/rfc10042.html)

还要单独检查 **SSH 主机和用户身份验证**。OpenSSH 10.6 启用了混合签名算法 `ssh-mldsa44-ed25519`，10.6p2 将其纳入允许使用的 CA 签名算法。只更新密钥交换不会改变现有主机和用户信任配置。[OpenSSH 10.6 和 10.6p2 发行说明](https://www.openssh.org/releasenotes.html#10.6p2)

**VPN 部署**需要针对具体协议和端点分别检查。IKEv2 有支持多次密钥交换的框架，也有用于混合后量子预共享密钥的另一项扩展。这些 RFC 描述的是协议能力。VPN 实际提供哪些选项，取决于网关、客户端、配置下发、所选算法、硬件卸载以及平台特定的密码模块。[RFC 9370，多次 IKEv2 密钥交换](https://www.rfc-editor.org/rfc/rfc9370.html) · [RFC 8784，IKEv2 后量子预共享密钥](https://www.rfc-editor.org/rfc/rfc8784.html)

{{< youtube id="lpC1oMiHrYw" title="The NSA Just Issued an Urgent Warning About Encryption…" enable="true" >}}

### 外观安全的端点可能隐藏着经典链路

**示例**：某福利门户在浏览器与 CDN 边缘节点之间协商混合 TLS。CDN 终止浏览器连接后，再与门户源站建立新连接。如果边缘节点到源站的会话只使用经典 ECDHE，那么在攻击者获得所需量子能力后，被记录的会话仍容易遭到后续解密。请检查边缘节点和源站的设置，再按需纳入数据库流量、备份及其他下游链路。[Cloudflare 源站 TLS 设置](https://developers.cloudflare.com/ssl/post-quantum-cryptography/pqc-to-origin/) · [TLS 1.3](https://www.rfc-editor.org/rfc/rfc9846.html)

{{< figure src="post-quantum-edge-to-origin.webp" alt="图示显示浏览器到边缘节点、边缘节点到源站的两个独立 TLS 会话，只有前者协商了混合密钥建立" >}}

### 证书支持需要单独迁移

**X.509 算法标识符**允许软件编码和识别证书算法。RFC 9881 定义 ML-DSA 标识符，RFC 9909 涵盖 SLH-DSA，RFC 9935 涵盖用于密钥封装的 ML-KEM 密钥。发布标识符只是其中一环。签发策略、信任存储、CA 工具、依赖证书的系统、吊销检查、测试基础设施以及运行旧操作系统的客户端，共同决定实际部署范围。在要求采用新证书配置前，先在真实设备群中验证注册、续期、吊销和恢复流程。[RFC 9881](https://www.rfc-editor.org/rfc/rfc9881.html) · [RFC 9909](https://www.rfc-editor.org/rfc/rfc9909.html) · [RFC 9935](https://www.rfc-editor.org/rfc/rfc9935.html)

## 为什么 FIPS 140-3 验证比软件支持耗时更久

**FIPS 203 于 2024 年 8 月定稿**。库支持、覆盖该实现的模块验证证书，以及产品在获批配置中的支持，是不同的里程碑。如果政策要求三者俱全，部署日期取决于最后完成的那一项。[FIPS 203](https://csrc.nist.gov/pubs/fips/203/final) · [FIPS 140-3](https://csrc.nist.gov/pubs/fips/140-3/final) · [NIST CMVP](https://csrc.nist.gov/projects/cryptographic-module-validation-program)

| 证据 | 证据说明 |
|---|---|
| **FIPS 203、204 或 205** | NIST 标准化的算法和参数集 |
| **Cryptographic Algorithm Validation Program（CAVP）** | 经过测试的算法实现符合适用要求 |
| **CMVP 模块证书** | 已定义的密码模块在记录的条件下满足 FIPS 140 要求 |
| **供应商配置指南和运行时证据** | 产品发行版本关联到该模块，并在获批配置中执行所需操作 |

**模块边界**解释了其中大部分差异。实验室会检查特定模块，包括角色、服务、敏感安全参数管理、自检和运行环境。Cryptographic Module Validation Program 会审查实验室提交的材料。证书可能带有条件限制、仅涵盖某些版本，或列出使用它的应用从未调用的服务。模块的 **Security Policy** 说明部署条件，供应商的集成文档则应说明产品如何满足这些条件。[NIST CAVP](https://csrc.nist.gov/projects/cryptographic-algorithm-validation-program) · [CMVP 管理手册](https://csrc.nist.gov/Projects/cryptographic-module-validation-program/cmvp-fips-140-3-management-manual)

**获批模式中的混合组标识符很重要**。RFC 10024 规定 `X25519MLKEM768` 中 ML-KEM 共享密钥位于前面。对于 `SecP256r1MLKEM768` 和 `SecP384r1MLKEM1024`，ECDHE 共享密钥位于前面。RFC 描述的获批混合派生方式要求第一种方案采用经过认证的实现。请检查模块安全策略和组织对两个组件的其他要求。[RFC 10024，第 5 节](https://www.rfc-editor.org/rfc/rfc10024.html#section-5)

### 公开日期说明了什么

**OpenSSL 3.5** 于 2025 年 4 月发布了 PQC 支持。NIST 的 **OpenSSL FIPS Provider 3.5.9 证书 #5586** 列出的初始验证日期为 **2026 年 11 月 13 日**，其中包含获批的 ML-KEM、ML-DSA 和 SLH-DSA 服务。库首次发布与该模块证书相隔约 19 个月。若要归因这段时间，需要分别核实供应商开发、实验室测试和 CMVP 审核所花的时间。[OpenSSL 3.5 发布公告](https://www.openssl-library.org/post/2025-04-08-openssl-35-final-release/) · [CMVP 证书 #5586](https://csrc.nist.gov/projects/cryptographic-module-validation-program/certificate/5586) · [模块安全策略](https://csrc.nist.gov/CSRC/media/projects/cryptographic-module-validation-program/documents/security-policies/140sp5586.pdf)

**Sansec HSM Cryptographic Module（证书 #5503）**的初始验证日期为 **2026 年 8 月 25 日**，并列出这三个算法系列的获批操作。采购难点在于找到经过验证的模块，覆盖产品所需的**确切操作、集成方式和运行环境**。例如，HSM 中获批的签名操作仍需兼容的证书颁发机构和充足的应用支持。[CMVP 证书 #5503](https://csrc.nist.gov/projects/cryptographic-module-validation-program/certificate/5503)

NIST 曾对符合条件的旧提交采用**有时限的临时验证计划**，证书两年后到期，并规定后续流程。原始提交截止日期早于 2024 年 1 月 1 日，通知截止日期早于 2024 年 10 月 1 日。2026 年的新 PQC 模块需要按照适用的 CMVP 规则走当前流程。请向供应商索取实际证书或状态、预期范围和目标平台。[CMVP 计划性转换](https://csrc.nist.gov/projects/cryptographic-module-validation-program/programmatic-transitions) · [正在处理的模块](https://csrc.nist.gov/projects/cryptographic-module-validation-program/modules-in-process/modules-in-process-list)

{{< figure src="pqc-module-to-production-dependencies.webp" alt="图示连接了算法标准、经过测试的实现、模块证书、产品集成和生产环境中协商出的连接" >}}

### 采购前要向供应商询问什么

1. **确认具体构建版本**。索取产品构建版本、密码模块版本、证书编号，以及安全策略涵盖的平台。
2. **验证具体服务**。询问哪些获批操作涵盖 ML-KEM 封装与解封装、选定混合组中的密钥建立，或签名与验证。
3. **索取运行时证明**。询问如何检查获批模式和协商组。检查两个端点以及任何中间 TLS 终止点。
4. **审查限制条件**。确认熵源、外部密钥、参数集、获批运行环境和更新方面的相关限制。
5. **规划延迟**。如果所需组合仍在审核中，请记录采购或部署依赖项。在生产中使用合规配置，并在政策允许的情况下提前开展兼容性测试。

**示例：**受监管的客户要求网关符合 FIPS 140-3。供应商提供了另一模块构建版本的证书，以及测试构建上混合协商的屏幕截图。请索取交付给客户的**生产构建版本**所对应的证书和安全策略，并在获批模式下验证实际混合服务。

## 2026 年 12 月的政府期限意味着什么

**最终版 NIST IR 8547**规定，在 **2030 年之后**逐步弃用指定的量子易受攻击签名和密钥建立方案，并在 **2035 年之后**禁止其用于 NIST 标准和指南。报告还为优先级较高的联邦系统列出更早目标。应将这些日期作为规划和标准转换的节点，而不是量子攻击何时变得实用的预测。[最终版 NIST IR 8547](https://csrc.nist.gov/pubs/ir/8547/final)

**行政命令 14412 和 OMB M-26-15**为美国联邦系统规定了更紧的迁移路线。行政命令要求联邦高价值资产和高影响系统在 **2030 年 12 月 31 日**前完成后量子密钥建立，在 **2031 年 12 月 31 日**前完成后量子数字签名迁移。OMB 备忘录为其涵盖的系统落实迁移，并将国家安全系统排除在范围之外。将任何日期用于采购或修复计划前，请确认适用的主管依据。[行政命令 14412](https://www.whitehouse.gov/presidential-actions/2026/06/securing-the-nation-against-advanced-cryptographic-attacks/) · [OMB M-26-15](https://www.whitehouse.gov/wp-content/uploads/2026/06/m-26-15-execution-of-the-migration-to-post-quantum-cryptography.pdf)

该命令第 6 节还指示 NIST 在 2026 年 6 月 22 日起 180 天内**修订 CMVP 流程以加快验证**。加快验证的指令并不会消除项目依赖，直到所需模块证书和产品配置真正可用为止。[行政命令 14412，第 6 节](https://www.whitehouse.gov/presidential-actions/2026/06/securing-the-nation-against-advanced-cryptographic-attacks/)

**国家安全系统**遵循适用的 NSA 和 CNSS 指南，包括适用用途的 CNSA 2.0。**2026 年 12 月 2 日**，NSA 敦促 NSS 所有者、运营者和供应商立即加快迁移。指南重点涉及密码清单、TLS 和信任依赖项、采购、经过验证的产品，以及对未来算法变化的支持。其他组织应根据合同、法规和数据保密期限确定日期。[NSA 2026 年 12 月公告](https://www.nsa.gov/Press-Room/Press-Releases-Statements/Press-Release-View/Article/4662430/nsa-advises-immediate-transition-to-post-quantum-cryptography-to-protect-nation/) · [NSA PQC 资源中心](https://www.nsa.gov/Cybersecurity/Post-Quantum-Cryptography-Resource-Hub/)

{{< youtube id="8cGDQRjm8xE" title="科技巨头与 NSA 发出加密紧急警告" enable="true" >}}

## 近期研究对整体安全意味着什么

### AI 改变了 RSA 威胁的哪些方面

**AI 已在帮助研究人员寻找更好的电路**。Li 等人 2026 年 11 月发布的预印本使用 LLM 为 Shor 算法中的量子算术搜索更优设计。研究团队报告称，估算的 RSA-2048 电路需要少于 10 亿次 Toffoli 操作。这是一种量子门，研究团队用它衡量电路成本。该研究验证了设计组件并估算了逻辑工作量，但没有报告执行完整电路或恢复真实 RSA-2048 密钥。[Li 等人，RSA-2048 量子编译](https://arxiv.org/abs/2611.31158)

**AI 辅助研究可能降低量子资源需求，也可能帮助找到经典捷径**。第二种结果即使没有量子计算机也会改变威胁。德国 BSI 在 12 月 3 日的评估中表示，根据现有信息，当前常规部署的密码技术没有立即、广泛的威胁。该机构警告，AI 辅助数学的进展可能缩短现有迁移时间表。若有人声称 RSA 已被破解，请查看是否使用有代表性的 2,048 位模数、是否独立验证了因子或有效的等价演示，以及是否说明了成本。弱生成密钥和缩小的测试用例只能回答范围较窄的问题。[BSI 风险评估](https://www.bsi.bund.de/DE/Service-Navi/Presse/Pressemitteilungen/Presse2026/261203_Umstieg_quantensichere_Kryptografie.html)

相同的证据边界也适用于其他密码原语。Anthropic 在 2026 年 7 月报告了对 **AES-128 十轮中的七轮**实施的改进攻击。完整 AES-128 使用全部十轮。另一方面，英国 NCSC 认为，近期关于格问题的理论研究并未对标准化的 **ML-KEM 或 ML-DSA**构成实用威胁，因此维持原有迁移建议。改变生产决策之前，请阅读受影响的算法、参数和计算模型。[Anthropic 关于减少轮数 AES 的研究](https://www.anthropic.com/research/discovering-cryptographic-weaknesses) · [英国 NCSC 对后量子研究的评估](https://www.ncsc.gov.uk/news/ncsc-statement-on-recent-post-quantum-cryptography-research)

### 如果 P = NP 呢？

**P 与 NP 的关系是经典计算领域的未解问题**。粗略而言，P 包含能在多项式时间内求解的判定问题。NP 包含候选答案能在多项式时间内验证的判定问题。整数分解的判定问题会问某个数在给定上限内是否存在非平凡因子。通过除法很容易检查候选因子。若能高效回答这些是或否问题，就可以不断缩小范围，直到找到因子。[Clay 数学研究所，P 与 NP](https://www.claymath.org/millennium/p-vs-np/) · [Stephen Cook 对该问题的正式定义](https://www.claymath.org/wp-content/uploads/2022/06/pvsnp.pdf)

**一个具有建设性且实用的 P = NP 结果，影响会超出 RSA**。通用高效搜索也会威胁其他公钥假设和对称密钥，因为用已知明文和密文检查候选密钥很容易。仅有多项式时间并不能说明常见参数规模下的实际运行时间。证明 P ≠ NP 会建立最坏情况下的差异，但仍可能存在高效因式分解或针对特定密码问题的攻击。Shor 算法已说明，RSA 的量子威胁不需要先解决这个经典问题。[Clay 数学研究所，P 与 NP](https://www.claymath.org/millennium/p-vs-np/) · [Goldreich 关于密码学复杂性](https://www.wisdom.weizmann.ac.il/~oded/PDF/cc-cry.pdf) · [Shor 的原始论文](https://arxiv.org/abs/quant-ph/9508027)

**安全取决于跨越组织边界的清点工作**。商业交易可能经过浏览器、托管网关、第三方 SaaS 和存储系统。浏览器版本、托管服务和网络设备按不同周期发布。请在每个边界记录负责人和证据，并把续期及替换节点写入供应商合同。

**算法敏捷性需要可执行的定义。**出现新密码原语时，可配置算法列表会有所帮助。设备群还需要容量、库、信任锚、监控和恢复流程，才能安全迁移。将敏捷性定义为**有证据证明可以测试、部署、测量并回滚到新的获批配置**。仅在政策允许的范围内保留旧算法，并为例外情况记录停用日期。没有部署证据的功能开关无法证明系统已准备就绪。[NIST 迁移路线图](https://csrc.nist.gov/pubs/ir/8547/final) · [NSA PQC 资源中心](https://www.nsa.gov/Cybersecurity/Post-Quantum-Cryptography-Resource-Hub/)

**集中化会带来紧迫性，但不代表要仓促替换**。混合密钥建立有助于降低意外弱点带来的风险。哈希签名等独立数学方法也能为防御方提供更多选择，前提是政策和产品限制允许。一次改动多个信任依赖项会增加中断风险。请按经过验证的网络路径和验证链迁移，并为每项例外保留责任人。[RFC 9954](https://www.rfc-editor.org/rfc/rfc9954.html) · [FIPS 205](https://csrc.nist.gov/pubs/fips/205/final)

{{< youtube id="1rQEGKjcVEM" title="Bank Encryption is Not Broken! - Computerphile" enable="true" >}}

## 具有可衡量检查项的部署计划

### 1. 清点密码学决策

记录**每个受支持的端点、客户端、协议、密码库、证书链、签名器、密钥存储、模块边界和数据保密期限**。还要包括交互式流量之外的任务，如批量导出、服务账户、离线备份、设备接入和灾难恢复。确定谁决定每条路径使用的密码配置。更改默认值前先收集基线。[NIST IR 8547](https://csrc.nist.gov/pubs/ir/8547/final) · [OMB M-26-15 清单与迁移指南](https://www.whitehouse.gov/wp-content/uploads/2026/06/m-26-15-execution-of-the-migration-to-post-quantum-cryptography.pdf)

### 2. 在受控路径上试点混合保密

选择一个具有**长期敏感流量且端点由你控制**的服务。观察有代表性的客户端和服务器是否协商了预期组，再检查每段 TLS 链路。在同一测试中加入旧客户端、受限链路和中间设备。记录算法组、成功率、握手 p95 时间、失败情况和恢复行为。注明测量结果及所用软件版本。需要时单独测试获批配置。[RFC 10024](https://www.rfc-editor.org/rfc/rfc10024.html)

### 3. 分别测试信任和签名

列出用于证书、软件、固件、启动流程、软件包仓库和内部签名记录的**签名器和验证器**。在预发布环境中，针对每个目标验证器测试新签名，也包括旧硬件和离线恢复工具。为密钥、信任锚和历史签名对象制定迁移计划。对于有状态哈希签名，请遵守适用的状态管理要求，或根据工作流程选用获批替代方案。[NIST SP 800-208](https://csrc.nist.gov/pubs/sp/800/208/final) · [NIST IR 8547](https://nvlpubs.nist.gov/nistpubs/ir/2026/NIST.IR.8547.pdf)

### 4. 为不受支持的软件制定退出计划

对于每项缺乏支持的依赖，记录**负责人、供应商里程碑、政策影响、受影响数据和替换日期**。为每项例外设定到期时间和可衡量的关闭理由。产品仍需使用多年却将密码边界硬编码的情况，应列为采购优先事项。

| 迁移检查 | 值得收集的证据 |
|---|---|
| **互操作性** | 证明每组所需端点协商出所选组或签名的测试结果 |
| **性能** | 迁移前后的连接成功率、p95 延迟、重试、CPU 和相关传输行为 |
| **合规性** | 准确的有效证书、安全策略、服务、运行环境和获批模式结果 |
| **信任连续性** | 已验证的注册、续期、吊销、固件恢复和回滚行为 |
| **旧系统例外** | 指定负责人、获准的备用配置、范围和退役日期 |

**下一步**：选出承载最长保密期限敏感数据的网络路径。找出每一段当前使用的密钥建立组。如果路径仍使用经典算法，确认首要阻碍来自对端、产品设置、协议还是验证要求。将签名和信任锚迁移安排在并行计划中。关闭两项计划之前，都需要运行系统的证据。

关于硬件和计算模型的背景，请阅读[量子计算与网络安全概述](/articles/the-future-of-quantum-computing-in-cybersecurity/)。

## 参考资料

### NIST 标准、验证和迁移政策

- [FIPS 203，ML-KEM 密钥封装](https://csrc.nist.gov/pubs/fips/203/final)
- [FIPS 204，ML-DSA 数字签名](https://csrc.nist.gov/pubs/fips/204/final)
- [FIPS 205，SLH-DSA 数字签名](https://csrc.nist.gov/pubs/fips/205/final)
- [FIPS 140-3，密码模块安全要求](https://csrc.nist.gov/pubs/fips/140-3/final)
- [NIST SP 800-227，密钥封装机制建议](https://csrc.nist.gov/pubs/sp/800/227/final)
- [NIST IR 8547 最终版，后量子密码标准迁移](https://csrc.nist.gov/pubs/ir/8547/final)
- [NIST CMVP 已验证模块查询](https://csrc.nist.gov/projects/cryptographic-module-validation-program/validated-modules/search)
- [行政命令 14412，保护国家免受高级密码攻击](https://www.whitehouse.gov/presidential-actions/2026/06/securing-the-nation-against-advanced-cryptographic-attacks/)
- [OMB M-26-15，落实后量子密码迁移](https://www.whitehouse.gov/wp-content/uploads/2026/06/m-26-15-execution-of-the-migration-to-post-quantum-cryptography.pdf)

### 互联网标准

- [RFC 9846, TLS 1.3](https://www.rfc-editor.org/rfc/rfc9846.html)
- [RFC 9954，TLS 1.3 混合密钥交换](https://www.rfc-editor.org/rfc/rfc9954.html)
- [RFC 10024，后量子与传统混合 TLS 组](https://www.rfc-editor.org/rfc/rfc10024.html)
- [RFC 10042，ML-KEM 与传统混合 SSH 密钥交换](https://www.rfc-editor.org/rfc/rfc10042.html)
- [RFC 9881，X.509 中的 ML-DSA](https://www.rfc-editor.org/rfc/rfc9881.html)
- [RFC 9909，X.509 中的 SLH-DSA](https://www.rfc-editor.org/rfc/rfc9909.html)
- [RFC 9935，X.509 中的 ML-KEM](https://www.rfc-editor.org/rfc/rfc9935.html)

### 量子硬件与密码分析

- [Shor 的多项式时间量子算法：整数分解与离散对数](https://arxiv.org/abs/quant-ph/9508027)
- [Gidney 对 RSA-2048 分解的估算](https://research.google/pubs/how-to-factor-2048-bit-rsa-integers-with-less-than-a-million-noisy-qubits/)
- [Pappalardo 等人对 cat 量子比特分解 RSA-2048 的资源估算](https://arxiv.org/abs/2610.37839v2)
- [Brown 等人关于量子处理器实时错误解码的研究](https://arxiv.org/abs/2612.02257)
- [Li 等人关于 AI 辅助编译 RSA-2048 分解电路的研究](https://arxiv.org/abs/2611.31158)
- [Clay 数学研究所，P 与 NP](https://www.claymath.org/millennium/p-vs-np/)

### 延伸观看

- [Did AI Just Crack Encryption?](https://www.youtube.com/watch?v=TRp1TyHHvoI)
- [科技巨头与 NSA 发出加密紧急警告：“请勿忽视”](https://www.youtube.com/watch?v=8cGDQRjm8xE)
- [The NSA Just Issued an Urgent Warning About Encryption…](https://www.youtube.com/watch?v=lpC1oMiHrYw)
- [Bank Encryption is Not Broken! - Computerphile](https://www.youtube.com/watch?v=1rQEGKjcVEM)
