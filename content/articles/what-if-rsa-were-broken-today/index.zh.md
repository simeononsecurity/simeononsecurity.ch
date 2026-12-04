---
title: "如果 RSA 今天被攻破，会发生什么？"
date: 2026-12-03
lastmod: 2026-12-03
draft: false
toc: true
description: "了解实际攻破 RSA 可能暴露什么、哪些 TLS 会话仍能保密，以及如何恢复证书、令牌和签名系统。"
genre: ["密码学", "事件响应"]
tags: ["RSA", "密码密钥泄露", "TLS", "前向保密", "PKI", "代码签名", "密码敏捷性"]
cover: "/img/cover/what-if-rsa-were-broken-today.webp"
coverAlt: "深色电路板上的陶瓷元件出现裂纹，周围有蓝色和琥珀色走线。"
coverCaption: ""
---

如果有人证明了一种可靠且成本可承受的方法，能够从普通公钥中恢复 RSA 私钥，就有两件事需要立即关注。**通过 RSA 密钥传输保护并记录下来的数据可能变得可读。依赖 RSA 签名的系统可能会接受伪造的身份、令牌或更新。** 之前使用临时 Diffie-Hellman 的 TLS 会话不会因单独恢复 RSA 密钥而失去机密性，前提是密钥交换仍然安全，且会话秘密没有泄露。[RFC 10015，旧版 TLS 密钥传输](https://www.rfc-editor.org/rfc/rfc10015.html) · [RFC 9846，TLS 1.3](https://www.rfc-editor.org/rfc/rfc9846.html)

这是一个假设的事件。德国 BSI 在 2026 年 12 月 3 日的评估中，根据当时掌握的信息，没有发现对正常部署的密码技术构成立即且普遍威胁的情况。以下响应假设已经有独立验证的方法，能够以受影响系统在意的成本恢复 RSA 私钥。若要了解量子计算机如何达到这一步，请阅读[后量子迁移指南](/articles/post-quantum-cryptography-rsa-migration/)。[BSI 2026 年 12 月评估](https://www.bsi.bund.de/DE/Service-Navi/Presse/Pressemitteilungen/Presse2026/261203_Umstieg_quantensichere_Kryptografie.html)

## 怎样才算 RSA 被攻破？

首先要确定**结果会危及哪些密钥和操作**。RSA 公钥包含一个模数。以实际可行的成本分解正确生成的模数，就能重建私钥能力，从而影响相关密钥长度的 RSA 加密和 RSA 签名。库在处理某种加密模式时出现缺陷，影响范围会窄一些。一个私钥泄露则需要排查共用该密钥的系统，以及该密钥所委托的信任关系。[RFC 8017，RSA 加密和签名](https://www.rfc-editor.org/rfc/rfc8017.html) · [NIST SP 800-57 第 1 部分，密钥泄露](https://csrc.nist.gov/pubs/sp/800/57/pt1/r5/final)

| 报告的结果 | 行动前要查明什么 | 首要响应 |
|---|---|---|
| 一个私钥泄露 | 同一密钥和相关信任在哪些地方被重复使用 | 更换密钥并移除受影响的信任关系 |
| 库或填充方式存在缺陷 | 哪些版本、操作和配置会暴露于该缺陷 | 安装补丁、禁用受影响的模式并评估密钥暴露情况 |
| 实际可行地恢复 RSA 私钥 | 哪些密钥长度和常见密钥分布受影响，以及每个密钥的成本 | 规划从各产品中移除受影响的 RSA 依赖 |

即使每个密钥需要一小时，对证书颁发机构、令牌发行方或更新签名方来说仍然很重要。一个受信任的密钥可能覆盖数千个系统。同样的成本作用于分散在无关服务中的独立生成密钥时，影响则不同。在把一次演示当作大规模暴露的衡量标准前，应询问**每个密钥所需资源、失败率和独立复现证据**。更换填充方式或哈希函数无法消除已恢复 RSA 私钥造成的泄露。[RFC 8017](https://www.rfc-editor.org/rfc/rfc8017.html) · [NIST 密钥管理指南](https://csrc.nist.gov/pubs/sp/800/57/pt1/r5/final)

## 哪些历史流量可能变得可读？

### 旧版 TLS 中的 RSA 密钥传输

在使用 `TLS_RSA_*` 密钥交换的旧版 TLS 中，客户端会使用服务器的 RSA 公钥加密预主密钥。如果有人记录了完整握手和加密流量，之后恢复 RSA 私钥就会暴露用于派生流量密钥的材料。数据密码套件可能使用了 AES-256。弱点在于会话如何获得 AES 密钥。**今天更换服务器证书无法保护之前的记录。** RFC 10015 已弃用 TLS 1.2 和 DTLS 1.2 中的 RSA 密钥传输。[RFC 10015，RSA 密钥传输](https://www.rfc-editor.org/rfc/rfc10015.html)

### 使用 RSA 身份验证的临时 Diffie-Hellman

在 TLS 1.2 `ECDHE_RSA` 连接中，临时椭圆曲线 Diffie-Hellman 建立共享秘密，RSA 则对交换进行身份验证。TLS 1.3 也支持使用 RSA 签名进行身份验证，但其完整公钥握手使用独立的密钥建立方式。单独恢复 RSA 签名密钥，无法从记录中得到临时秘密。**如果客户端继续信任已泄露的身份验证，未来连接就有被冒充的风险。** 攻击者还需要能向这些客户端呈现冒充的端点。[RFC 10015](https://www.rfc-editor.org/rfc/rfc10015.html) · [RFC 9846，身份验证和前向保密](https://www.rfc-editor.org/rfc/rfc9846.html)

{{< figure src="rsa-tls-retrospective-exposure.webp" alt="两条 TLS 路径。恢复服务器密钥后，RSA 密钥传输会暴露记录的流量。临时 Diffie-Hellman 可防止单独恢复 RSA 密钥解密过去流量，但未来经过 RSA 身份验证的会话仍面临被冒充的风险。" caption="比较每条已记录连接的密钥建立方式和身份验证方式。" >}}

这一差异适用于**仅 RSA 被攻破**的情况。能够大规模运行 Shor 算法的量子系统也会威胁传统 Diffie-Hellman 和椭圆曲线所用的离散对数。重新恢复的会话和早期数据应与完整握手分开评估，因为它们的密钥建立属性不同。使用混合 ML-KEM 密钥建立的会话具有不同的机密性依赖关系，但证书链和握手签名仍需单独评估。[NIST IR 8547](https://csrc.nist.gov/pubs/ir/8547/final) · [RFC 9846，会话恢复和早期数据](https://www.rfc-editor.org/rfc/rfc9846.html) · [RFC 10024，混合 TLS 组](https://www.rfc-editor.org/rfc/rfc10024.html)

### 加密的电子邮件、备份和导出文件

存储数据也有类似区别。加密归档通常会存放 AES 密文，以及针对每位接收者封装的一份数据密钥副本。**恢复接收者的 RSA 密钥会危及所有可访问的旧副本，只要这些副本使用该密钥封装。** 查看信封或密钥管理记录，确认实际使用的封装算法。S/MIME 和 CMS 支持多种机制，因此文件格式本身并不能证明存在暴露风险。[RFC 8551，S/MIME](https://www.rfc-editor.org/rfc/rfc8551.html) · [RFC 9690，CMS 中的 RSA-KEM](https://www.rfc-editor.org/rfc/rfc9690.html)

如果第三方已经持有旧的封装密钥和密文，重新封装自己的副本并不会让对方的副本无法解密。对于你控制的数据，应使用受支持的封装机制生成新的数据密钥；如果现有数据密钥可能已经暴露，则重新加密。对归档、不可变备份和保留的事件证据执行适用的保留要求。[NIST SP 800-57 第 1 部分，密钥恢复和泄露](https://csrc.nist.gov/pubs/sp/800/57/pt1/r5/final)

## 哪些身份将不再可信？

### 网站和证书颁发机构

从**完整证书路径**开始检查。RSA 叶证书密钥用于验证特定网站或一组名称。CA 密钥泄露的影响更大，因为客户端信任在该 CA 授权下签发的证书，同时还受到适用的名称和策略约束。使用椭圆曲线公钥的叶证书仍可能依赖 RSA 中间 CA 或 RSA 信任锚。检查每个颁发者密钥，以及客户端接受的握手签名。[RFC 5280，证书路径验证](https://www.rfc-editor.org/rfc/rfc5280.html) · [RFC 9846，证书身份验证](https://www.rfc-editor.org/rfc/rfc9846.html)

单个叶密钥泄露通常需要换密钥、撤销证书并重新签发。**如果整个算法被攻破，还需要协调更改客户端和信任库所接受的内容。** 使用受影响 RSA 的新证书会重新引入同一依赖。如果泄露的 CA 仍受信任，仅更换合法网站的证书，客户端仍可能接受该 CA 签发的另一个有效证书。协调 CA 和信任库操作，从实际客户端群组测试替代路径，并考虑固定公钥的系统。[CA/Browser Forum TLS 基线要求](https://cabforum.org/working-groups/server/baseline-requirements/requirements/) · [RFC 5280](https://www.rfc-editor.org/rfc/rfc5280.html)

{{< figure src="rsa-certificate-trust-path.webp" alt="客户端信任一个 RSA 根证书和一个 RSA 中间证书。中间证书为 ECDSA 叶证书签名，因此连接在颁发者层面仍依赖 RSA。" caption="叶证书的公钥算法只是一个依赖项。也要检查颁发者密钥和信任锚。" >}}

### API 令牌和管理访问

接受 `RS256` 的 API 信任令牌声明上的 RSA 签名。如果能恢复发行方私钥，仍信任相应公钥的服务可能会通过伪造令牌的签名验证。**较短的令牌有效期只能缩短被盗令牌的可用时间。** 只要服务仍接受该密钥，恢复的密钥仍可签署新的令牌。找出所有接受该发行方的服务，根据情况停止接受受影响的签名密钥和算法，并检查 API 网关和应用缓存的签名密钥。[RFC 7518，JOSE 算法](https://www.rfc-editor.org/rfc/rfc7518.html) · [RFC 8725，JWT 最佳实践](https://www.rfc-editor.org/rfc/rfc8725.html)

SSH 也将主机和用户身份验证与传输密钥交换分开。`rsa-sha2-256` 和 `rsa-sha2-512` 使用 RSA 密钥，但采用比旧 `ssh-rsa` 签名方案更强的哈希函数。恢复 RSA 密钥也会影响这些签名。在宣布环境安全之前，应检查可信服务器的主机密钥、用户密钥和 SSH 证书颁发机构。建立经过验证的方式，让客户端获取替换的主机密钥。[RFC 8332，SSH 中的 RSA 签名](https://www.rfc-editor.org/rfc/rfc8332.html) · [RFC 9142，SSH 密钥交换](https://www.rfc-editor.org/rfc/rfc9142.html)

### 软件、固件和长期签名

软件更新依赖客户端识别的密钥。如果设备信任受影响的 RSA 签名根密钥，在构建服务器上安装新的签名方只会改变下一个版本，不会改变设备的验证策略。依赖替换方案前，应规划**已安装的验证器如何获取新的信任锚并拒绝旧签名**。如果用于信任迁移的所有授权密钥都已泄露，恢复可能需要独立的分发或配置渠道。[The Update Framework 规范，根密钥和恢复](https://theupdateframework.github.io/specification/latest/)

对于旧版本，应保留已知良好的制品、哈希、签名元数据和独立记录。只有当时间戳自身的信任链和时间证据仍可靠时，时间戳才有帮助。检查时间戳的来源，以及适用于历史签名的验证策略。[RFC 3161，时间戳协议](https://www.rfc-editor.org/rfc/rfc3161.html) · [NIST 密钥管理指南](https://csrc.nist.gov/pubs/sp/800/57/pt1/r5/final)

{{< youtube id="TRp1TyHHvoI" title="Did AI Just Crack Encryption?" enable="true" >}}

## 响应人员应先做什么？

### 1. 确认范围并保留证据

将最初的报告视作事件线索。查明受影响的操作、密钥长度范围、所需资源、演示和独立评估。分别记录组织已确认的事项和未解决的问题。保留**握手元数据、证书链、签名密钥标识、信任库版本、已知良好的制品和相关日志**。根据事件处理策略保护受限证据。评估机密性暴露需要历史证据，评估冒充风险需要当前配置。[NIST SP 800-61 Rev. 3，事件响应](https://csrc.nist.gov/pubs/sp/800/61/r3/final)

### 2. 按信任和机密性暴露安排工作

| 依赖项 | 要收集的证据 | 首要遏制措施 |
|---|---|---|
| RSA CA 或签名机构 | 信任路径、验证器和委托密钥 | 协调撤销或取消信任，并建立经过验证的替代方案 |
| RSA 令牌签名方 | 发行方和验证器的密钥 ID、接受的算法、密钥分发方式 | 停止接受受影响的签名方，并恢复经过验证的签名路径 |
| 旧版 RSA TLS 密钥传输 | 每段网络链路上协商的会话和受影响的历史密钥 ID | 移除 RSA 密钥传输，并评估留存流量的暴露风险 |
| 由 RSA 封装的数据密钥 | 密文副本、接收者密钥和保留要求 | 保护可访问的副本并轮换已暴露的加密材料 |
| 固件或软件包签名 | 设备信任锚、更新策略和恢复机制 | 恢复受影响的更新路径之前，先验证安全的信任迁移 |

优先级取决于**哪种信任关系覆盖的系统最多，以及哪种机密性损失最难挽回**。使用混合 TLS 交换的身份提供商也需要评估令牌签名密钥。如果旧网关传输的数据未来多年仍然敏感，应尽早处理。记录每项行动的负责人和完成所需的证据。[NIST SP 800-57 第 1 部分](https://csrc.nist.gov/pubs/sp/800/57/pt1/r5/final) · [NIST 密码敏捷性指南](https://nvlpubs.nist.gov/nistpubs/CSWP/NIST.CSWP.39-upd1.pdf)

### 3. 替换信任并在真实路径上测试结果

根据已确认的故障选择替代方案。如果传统攻击结果影响 RSA，且独立分析支持椭圆曲线算法，那么对于具备兼容对端的应用，现有椭圆曲线选项可能提供短期遏制。如果威胁也影响离散对数，就要为每种协议规划后量子密钥建立和身份验证。**ML-KEM 和 ML-DSA 的用途不同。** 实施替代方案前，应确认支持的组、证书链、需要时的获批密码模块和服务，以及恢复路径。[NIST IR 8547](https://csrc.nist.gov/pubs/ir/8547/final) · [RFC 10024](https://www.rfc-editor.org/rfc/rfc10024.html)

成功和失败都要测试。确认替代方案在预期客户端上有效、旧密钥会失败、轮换能触达缓存中的验证器，以及不受支持的客户端会收到受控失败。分别测试浏览器到边缘端以及边缘端到源站的链路。更新后，记录配置策略，以及每个受测客户端或服务协商或接受的算法。[NIST 密码敏捷性指南](https://nvlpubs.nist.gov/nistpubs/CSWP/NIST.CSWP.39-upd1.pdf)

## 一个实际事件场景

一家公司在其福利服务中发现了三项 RSA 依赖。面向客户的网站有一个用于 TLS 1.3 的 RSA 证书，正在审查的完整会话使用了临时 ECDHE。旧网关曾为合作伙伴数据流接受静态 RSA 传输。同一家公司的 API 网关接受来自 RSA 发行方的令牌。假设已经确认仅恢复 RSA 密钥的方法在实践中可行，且会话秘密没有泄露。

1. **身份团队**更换令牌签名方，并从每个验证器中移除旧密钥。在受控环境中，他们使用内部测试令牌验证旧密钥签名会被拒绝。
2. **Web 团队**更换受影响证书的信任关系，并在受支持的客户端上验证新证书链和握手算法。仅恢复 RSA 密钥无法解密的历史 ECDHE 会话不在该评估范围内。
3. **数据团队**找出旧合作伙伴数据流使用的时间段和密钥。他们禁用旧交换，并评估之前记录的哪些传输可能暴露敏感数据。

这三项依赖都涉及 RSA，但关闭它们所需的证据不同。一支团队验证**发行方密钥遭到拒绝**，另一支团队检查**当前身份验证路径**，第三支团队记录**历史暴露风险**。在事件记录中将这些结论分开。[RFC 10015](https://www.rfc-editor.org/rfc/rfc10015.html) · [RFC 9846](https://www.rfc-editor.org/rfc/rfc9846.html) · [RFC 8725](https://www.rfc-editor.org/rfc/rfc8725.html)

## 这对你意味着什么？

如果你使用受影响的服务，请遵循经过验证的安全公告，并通过可信分发渠道安装浏览器、操作系统和应用更新。如果服务确认凭据暴露，请通过其经过验证的恢复流程更换受影响的凭据。如果你收到相互矛盾的紧急安全更新消息，请先通过已知渠道联系供应商或服务，再采取行动。

如果你运营一项服务，请选取一笔关键交易，并列出**所有用于建立机密性、验证连接身份、签署身份或验证软件更新的密钥**。记录谁控制每个验证器，以及验证器如何获取替代方案。趁可信更新路径仍然可用时测试变更。最有用的准备，是证明系统会接受新的信任关系并拒绝旧关系。[NIST SP 800-61 Rev. 3](https://csrc.nist.gov/pubs/sp/800/61/r3/final) · [NIST 密码敏捷性指南](https://nvlpubs.nist.gov/nistpubs/CSWP/NIST.CSWP.39-upd1.pdf)

## 参考资料

- [RFC 8017，RSA 密码规范](https://www.rfc-editor.org/rfc/rfc8017.html)
- [RFC 10015，弃用旧版 TLS 1.2 和 DTLS 1.2 密钥交换](https://www.rfc-editor.org/rfc/rfc10015.html)
- [RFC 9846，TLS 1.3](https://www.rfc-editor.org/rfc/rfc9846.html)
- [RFC 5280，互联网 X.509 证书和 CRL 配置文件](https://www.rfc-editor.org/rfc/rfc5280.html)
- [NIST SP 800-57 第 1 部分 Rev. 5，密钥管理](https://csrc.nist.gov/pubs/sp/800/57/pt1/r5/final)
- [NIST SP 800-61 Rev. 3，事件响应建议](https://csrc.nist.gov/pubs/sp/800/61/r3/final)
- [NIST IR 8547，后量子迁移指南](https://csrc.nist.gov/pubs/ir/8547/final)
- [NIST CSWP 39-upd1，实现密码敏捷性的注意事项](https://nvlpubs.nist.gov/nistpubs/CSWP/NIST.CSWP.39-upd1.pdf)
- [Did AI Just Crack Encryption? | Low Level](https://www.youtube.com/watch?v=TRp1TyHHvoI)
