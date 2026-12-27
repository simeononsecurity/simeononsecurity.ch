---
title: "如何在 Linux 上使用 NVIDIA GPU 在 Suprnova 矿池挖 NEB"
date: 2026-11-28
lastmod: 2026-12-27
toc: true
draft: false
description: "使用 NVIDIA GPU 在 Linux 上挖 NEB。比较 Suprnova、HeroMiners、2Miners 和 LuckyPool 的 TLS 地址、手续费和最低付款额。"
genre: ["GPU 挖矿", "Linux"]
tags: ["NEB 挖矿", "Neural Engine Byte", "Suprminer", "Suprnova", "RTX 3070", "矿池付款"]
cover: "/img/cover/neb-gpu-pool-payout.webp"
coverAlt: "NEB 矿池挖矿的三个步骤：GPU 提交份额、矿池记账、款项付至钱包。"
coverCaption: ""
---

**要在 Linux 上挖 Neural Engine Byte（NEB），请向 Suprminer 提供你的 NEB 公开收款地址，并连接 Suprnova 矿池的 TLS 端口 7806。** 第一项有效信号是挖矿软件显示有份额获接受。第二项是矿池在同一地址下显示对应的矿工标识。在我们于 2026 年 11 月进行的测试中，三张 GeForce RTX 3070 均通过这两项检查。这次测试使用 Suprminer v1.9.63，时间早于 12 月的网络升级。[Suprnova 设置指南](https://neb.suprnova.cc/StartMining.html)

## 要点

- 只向矿池提供你的 **公开收款地址**。将加密钱包文件和密码保存在你信任的计算机上。
- 确认 **每张选定的 GPU 都有份额获接受**，并核对 Suprnova 上的矿工名称。
- 选择备用矿池前，先比较 [NEB 矿池地址](#compare-neb-mining-pools)。
- 跟踪奖励 **从未确认变为可支付** 的过程，再把这笔币计入可用金额。

## 开始前

- **硬件和用时。** 本指南使用 x86-64 Linux 和 NVIDIA RTX 3070。本文指定版本的挖矿软件支持 GTX 16 系列及 RTX 20 至 50 系列，建议使用 NVIDIA 驱动 610 或更新版本。驱动正常运行时，设置约需 15 至 30 分钟，另需等待份额提交和付款。你需要能够使用 Shell，并拥有可写入的目录。请以普通用户身份运行挖矿软件。
- **钱包和软件。** NEB 项目提供钱包，Suprnova 单独分发 Suprminer。将两份下载分别存放在不同目录中，以免混淆各自的校验和文件。[NEB 钱包发布页](https://github.com/SilasEigen/neb/releases/tag/v1.2.0) · [下文使用的 Suprminer 版本](https://github.com/ocminer/suprminer/releases/tag/v1.9.120)
- **显卡选择。** 运行 `nvidia-smi -L`，记录为本次测试预留的每张 GPU 的 UUID。先停止这些卡上的其他任务。下方的 Shell 示例使用一张 GPU。矿池允许同一矿工使用多张 GPU。[Suprminer 的 NEB 挖矿指南](https://github.com/ocminer/suprminer/blob/v1.9.120/docs/NEB_RELEASE_GUIDE.md)

## 1. 创建钱包并保存收款地址

在可信的计算机上下载适用于你所用操作系统的 **NEB 1.2.0 钱包安装包**。Linux 版随附签名密钥、已签名的校验和清单和压缩包签名。根据项目的发布说明核对密钥指纹，验证签名和压缩包，然后解压。钱包和挖矿软件可以在不同计算机上运行。[钱包发布页和验证说明](https://github.com/SilasEigen/neb/blob/v1.2.0/README.md#releases)

已发布的 x86-64 Linux 钱包要求 **glibc 2.34 或更新版本**。在运行钱包的计算机上执行 `getconf GNU_LIBC_VERSION` 检查版本。对于 x86-64 Linux，将 [NEB 1.2.0 发布页](https://github.com/SilasEigen/neb/releases/tag/v1.2.0) 提供的压缩包及其对应的 `.sig` 和 `release-key.asc` 放在同一目录下。先显示密钥信息。

```bash
gpg --show-keys --with-fingerprint release-key.asc
```

将指纹与项目发布说明中的 **EBF3 A9A0 37BC D121 0464 2A30 D7FC 5241 9E25 BBC4** 核对。只有两者一致才继续。下面的操作会先验证压缩包的分离式签名，再解压。

```bash
wallet_archive=neb-1.2.0-linux-x86_64.tar.gz
gpg --import release-key.asc &&
  gpg --verify "$wallet_archive.sig" "$wallet_archive" &&
  tar -xzf "$wallet_archive"
```

进入解压后包含 `neb-wallet` 的目录，使用一个尚未使用的钱包文件名。项目文档列出了以下命令。如果你已有 NEB 主网钱包，请跳过创建步骤。

```bash
umask 077
./neb-wallet --wallet wallet.txt new
./neb-wallet --wallet wallet.txt address
```

**备份加密钱包文件及其密码。** 只将以 `neb1` 开头的公开地址复制到矿机。Suprnova 使用该地址作为你的账户。下文的挖矿密码 `x` 是矿池使用的占位值。[NEB 钱包文档](https://github.com/SilasEigen/neb/blob/v1.2.0/docs/testnet.md#wallet) · [Suprnova 设置指南](https://neb.suprnova.cc/StartMining.html)

## 2. 验证 Suprminer 并检查数据集

在当前网络中，使用 NVIDIA GPU 时请选择 **Suprminer v1.9.79 或更新版本**。自 2026 年 12 月 9 日的第 30420 个区块起，每次 NEB 挖矿尝试都使用 Kepler 和 TESS 两个模型。[Suprminer 网络升级说明](https://github.com/ocminer/suprminer/releases/tag/v1.9.79)

在矿机上使用一个空目录，从 [Suprminer v1.9.120 下载页](https://github.com/ocminer/suprminer/releases/tag/v1.9.120) 下载 `suprminer-1.9.120-linux-x86_64.tar.gz`。下方的哈希摘要 **仅适用于此 Linux NVIDIA 构建版本**。如果校验失败，请停止操作，先别解压。若使用其他版本，请获取与所下载文件完全对应的摘要。[发布方提供的 SHA-256 校验和](https://github.com/ocminer/suprminer/releases/download/v1.9.120/suprminer-1.9.120-linux-x86_64.tar.gz.sha256)

```bash
archive=suprminer-1.9.120-linux-x86_64.tar.gz
printf '%s  %s\n' \
  dfd8e43ec85fb52f838008e9ed9acb2d28e5f7f80bd1b03468758d0adfc16362 \
  "$archive" | sha256sum --check --strict - &&
  tar -xzf "$archive" &&
  cd suprminer-1.9.120
```

使用 `nvidia-smi -L` 查到的 GPU UUID 进行设置。Suprminer v1.9.120 首次运行时会下载并验证 `neb-datasets.bin`。离线安装时，将 **16,087,037 字节的主网数据集** 复制到可执行文件所在的目录，或传入 `--neb-dataset /path/to/neb-datasets.bin`。自检会分别比较两种工作负载的 GPU 计算结果和 CPU 基准结果，然后退出。[数据集发布页](https://github.com/SilasEigen/neb/releases/tag/v1.0.1) · [挖矿软件自检和离线选项](https://github.com/ocminer/suprminer/blob/v1.9.120/docs/NEB_RELEASE_GUIDE.md)

```bash
export CUDA_VISIBLE_DEVICES='GPU-REPLACE-WITH-YOUR-UUID'
./suprminer-neptune -a neb -d 0 --neb-test
```

## 3. 连接矿池并核对矿工

将下方的地址替换为你的收款地址，保留 `.rig01` 后缀作为矿工标识。先在前台启动，以便看到连接错误。**端口 7806 用于加密连接下的矿池挖矿。端口 7807 用于独立挖矿**，其付款模式不同。[Suprnova 端口和设置](https://neb.suprnova.cc/StartMining.html)

```bash
./suprminer-neptune -a neb -d 0 \
  -o stratum+ssl://neb.suprnova.cc:7806 \
  -u YOUR_NEB_ADDRESS.rig01 -p x
```

这里，`-a` 选择 NEB，`-d` 选择可见的 GPU，`-o` 指定矿池连接端点，`-u` 提供地址和矿工名称。单卡运行成功时，GPU 0 会显示有份额获接受，你的地址下也会出现名为 `rig01` 的矿工。

在三卡实测中，我们在 `CUDA_VISIBLE_DEVICES` 中将三个选定的 UUID 设为逗号分隔的列表，并使用 `-d 0,1,2`。这些数字按顺序对应可见设备列表中的各项。三张卡提交的份额均有获接受的记录。**检查每张卡获接受的份额数**，然后将 *不带* 矿工后缀的公开地址粘贴到 [Suprnova 矿工面板](https://neb.suprnova.cc/YourStats.html)。

### 比较 NEB 矿池 {#compare-neb-mining-pools}

选择距离较近的 TLS 服务器加入矿池挖矿。以下是截至 2026 年 12 月 27 日各运营方公布的设置，四个示例端口都已成功建立 TLS 连接。11 月的实测使用 Suprnova。其他矿池是否接受份额以及是否付款，还需通过挖矿测试确认。

| 矿池 | 联合挖矿 TLS 地址 | 矿池手续费 | NEB 最低付款额 |
|---|---|---|---|
| [Suprnova 设置指南](https://neb.suprnova.cc/StartMining.html) | `stratum+ssl://neb.suprnova.cc:7806` | 1% | 0.01 NEB |
| [HeroMiners 设置指南](https://neb.herominers.com/how-to-mine-neb/) | `stratum+ssl://us2.neb.herominers.com:1120` | 1% | 1 NEB |
| [2Miners 设置指南](https://neb.2miners.com/help#servers-ssl) | `stratum+ssl://us-neb.2miners.com:19494` | 1% | [1 NEB](https://neb.2miners.com/) |
| [LuckyPool 设置指南](https://neb.luckypool.io/how-to-mine) | `stratum+ssl://eu.lproute.com:3370` | 1% | [1 NEB](https://luckypool.io/neb) |

HeroMiners 无需注册，直接用你的 NEB 地址作为登录标识。该服务支持联合挖矿和独立挖矿。可支付余额达到 1 NEB 后，矿池每小时批量支付 NEB。与表中参数比较时，请选择联合挖矿。[HeroMiners 手续费和付款规则](https://neb.herominers.com/)

手动切换矿池前，先停止挖矿软件。如果新矿池支持 Suprminer，将 `-o` 的值替换为该矿池的 TLS 地址。地址、矿工后缀和密码格式以矿池指南为准。如果运营方推荐其他软件，请使用支持 12 月网络升级的版本。重启后，等待挖矿日志出现一个已接受的份额，再在新矿池的面板中查询你的公开地址。每个矿池独立记录余额。切换前，核对旧余额是否达到原矿池的最低付款额。

## 4. 跟踪首个份额直至收到付款

以下付款步骤适用于 Suprnova。

| 你看到的情况 | 要检查的事项 |
|---|---|
| **已接受的份额数增加，余额仍为空** | 份额记录已完成的工作。Suprnova 矿池找到区块后，按最近 N 个份额支付（PPLNS）的规则分配奖励。 |
| **算力与 11 月结果不同** | 在第 30420 个区块之前，Kepler 和 TESS 在交替区块上以不同速率运行。请比较使用相同网络规则的测试，或跟踪多个区块的矿池入账金额。 |
| **GPU 自检失败，或所有份额均被拒绝** | 检查选定的 GPU 和数据集。继续前，先查看报告的首项不匹配。 |
| **余额显示未确认的 NEB** | 区块获得一次确认时，Suprnova 先将奖励记入未确认余额，达到 101 次确认后转为可支付余额。 |
| **可支付余额达到 0.01 NEB** | 使用默认设置时，查看按 UTC 每小时处理的下一批付款。网络手续费由收款人分摊。 |

Suprnova 列出的费率为 **1% 的矿池手续费**，Suprminer 的 **NEB 开发者费率为 0%**。在区块补贴的初始阶段，每个区块新发行的 20 NEB 中，19 NEB 归矿工或矿池，另有一枚按共识规则归项目方。区块内的交易手续费由 Suprnova 留存。[矿池费率、奖励成熟条件和付款条款](https://neb.suprnova.cc/)

## 决定是否继续挖矿

按 **Ctrl+C** 停止在前台运行的测试。记录观测时间、起止余额、实收款项和用电量。插座电量计测得的用电量包括风扇用电和电源转换损耗。每日利润较低时，这些成本的影响最大。实算示例见 [三张 RTX 3070 挖 NEB 与 Pearl 的收益对比](/articles/neb-vs-pearl-rtx-3070-mining-profitability/)。关于 Kepler 和 TESS 的背景，参阅 [NEB 的训练证明会产生什么](/articles/neb-blockchain-proof-of-training/)。
