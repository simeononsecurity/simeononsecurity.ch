---
title: "三张 RTX 3070 挖矿收益对比：NEB 与 Pearl"
date: 2026-11-28
lastmod: 2026-11-28
toc: true
draft: false
description: "按 $0.115/kWh 的电价，对比 NEB 矿池入账收益与同一组三张显卡的 Pearl 估算收益，了解 NEB 的电费盈亏平衡币价，以及 Pearl 的 FP8 提案对 RTX 30 和 RTX 40 系列的影响。"
genre: ["GPU 挖矿", "加密货币"]
tags: ["NEB 与 Pearl 对比", "RTX 3070 挖矿收益", "Neural Engine Byte", "Pearl FP8", "GPU 电费", "Ada Lovelace"]
cover: "/img/cover/neb-pearl-3070-daily-margin.webp"
coverAlt: "三张 RTX 3070 的每日 GPU 净收益对比，左侧按 NEB 矿池入账收益计算，右侧为 Pearl 估算值。"
coverCaption: ""
---

用我们这三张 RTX 3070 挖矿，Pearl 的 **预估每日 GPU 净收益更高**。按 $0.115/kWh 的电价计算，Neural Engine Byte（NEB）试挖 **扣除 GPU 电费后折合每日净收益 $1.01**。如果所有未确认奖励都达到结算条件，则折合每日净收益 **$1.25**。同一组三张卡挖 Pearl（PRL）的估算净收益为 **每天 $2.81**。这次试挖中，NEB 的收益足以覆盖显卡板卡功耗对应的电费。如果挖 Pearl 变得不划算，NEB 值得重新评估。净收益未计入显卡购置成本。

## 三张 RTX 3070 挖 NEB 的实际收益

截至 **2026 年 11 月 28 日晚上 7:38（美国中部时间）**，Suprnova 矿池测试已运行约 22.13 小时。三张卡在矿池中共用一个矿工标识。Suprnova 的账户 API 显示，**已支付 3.17454 NEB，已确认待支付 0.86145 NEB，未确认 0.51558 NEB**。

矿池 API 中的 `totalBalance` 为 4.03599 NEB，其中包含以往已支付的款项。加上尚未达到结算条件的入账收益，矿池账户迄今累计获得 4.55157 NEB。这些入账收益还包括正式计时前紧接着进行的两次短暂调试试跑。[Suprnova 支付条款](https://neb.suprnova.cc/) · [矿池 API 文档](https://neb.suprnova.cc/API.html)

我们按矿池提供的 SafeTrade NEB/USDT 报价，以 **每枚 NEB $0.442** 估算入账收益的价值，并按 USDT 与美元等值计算。行情源显示，过去 24 小时的成交额约为 14,049 USDT。最近一笔成交价可作为估值依据。指定数量实际能卖到的价格取决于买单、买卖价差和手续费。本次测试没有进行任何卖出交易。[Suprnova 行情源](https://neb.suprnova.cc/api/pools/neb/price) · [NEB 上市交易市场](https://hashrate.no/coins/NEB/markets)

| 三张卡合计，每日金额（美元） | NEB，仅计已确认 / 含未确认 | Pearl 估算值 |
|---|---:|---:|
| **扣费前总收入** | 未测量 | $3.67 |
| **扣除矿池费和挖矿软件费后的收入** | $1.93 / $2.18 | $3.56 |
| **GPU 电费** | $0.93 | $0.75 |
| **扣除 GPU 电费后的净收益** | **$1.01 / $1.25** | **$2.81** |

所有数值均用未四舍五入的原始数据计算。即使计入尚未达到结算条件的 NEB，**按三张卡合计，Pearl 的估算日净收益仍高出 $1.55**，NEB 的净收益比 Pearl 低 55%。已支付和待支付的入账收益均已扣除 Suprnova 的 1% 矿池费。Suprminer 挖 NEB 的费率为 0%。根据 7,837 次遥测读数，三张卡的平均总板卡功耗为 336.9 W，折合每天约 8.09 kWh。每张卡的功耗上限均设为 120 W。[Suprnova 矿池条款](https://neb.suprnova.cc/)

## 同一组三张卡的 Pearl 收益如何估算

切换前一刻，挖矿软件报告三张卡的算力分别为 **70.22、70.25 和 70.23 TH/s**，对应的板卡功耗分别为 **89.6、93.6 和 88.7 W**。我们用总算力 210.70 TH/s 乘以 Hashrate.no 给出的即时收益率，即每 TH/s 每天 $0.0174，再扣除 LuckyPool 的 1% 矿池费和 SRBMiner 3.9.0 挖 Pearl 的 2% 开发者费，最后扣除电费。TH/s 是 Pearl 工作负载的算力单位。直接拿 Pearl 的 TH/s 和 NEB 的 MH/s 相除，所得比值没有意义。[Pearl 收益率](https://hashrate.no/coins/PRL) · [LuckyPool 条款](https://pearl.luckypool.io/) · [SRBMiner 3.9.0 费率表](https://github.com/doktor83/SRBMiner-Multi/blob/3.9.0/README.md)

| 对比项目 | 计算方法 |
|---|---|
| **NEB 折算每日收入** | 入账 NEB 数量 × 24 ÷ 22.13 小时 × $0.442 |
| **Pearl 扣费后收入** | 210.70 × $0.0174 × 0.99 × 0.98 |
| **每日电费** | 板卡功耗（W）÷ 1,000 × 24 × $0.115 |

**两列数据的依据不同。** NEB 按矿池实际入账收益折算为日收入。Pearl 采用切换前的读数和随后取得的市场收益率。两列数据均未展示同一时段内的 24 小时实际到账额、持续的收益反超或按插座电表读数核算的利润。净收益未计入主机耗电、散热用电、电源转换损耗、硬件成本、支付手续费和卖出成本。对比也未计入 Pearl 的可选合并挖矿收益。[Pearl 矿池选项](https://pearl.luckypool.io/) · [Pearl 挖矿配置与收益分析](/articles/pearl-prl-mining-guide-2026/)

## Pearl 迁移到 FP8 对 RTX 30 和 RTX 40 系列意味着什么

截至 11 月 28 日，**Pearl 已在测试网启用 FP8**。11 月 26 日合入的共识变更尚未设定主网激活的区块高度。这里的 FP8 指采用特定舍入规则的八位浮点矩阵运算。规则纳入了 H100 和 B200 两套运算规范。GPU 即使支持部分 FP8 运算，运行结果也未必符合任一规范的验收要求。[已合入的 Pearl 共识变更](https://github.com/pearl-research-labs/pearl/pull/528) · [验证器的设备运算规范](https://github.com/pearl-research-labs/pearl/blob/adbfbbac351311859f7f662060f40ef6e57fe109/zk-pow/src/v4/api/public_params.rs)

- **RTX 30 系列，包括我们使用的 3070。** Ampere 的 Tensor Core 不支持原生 FP8 运算。如果主网启用已合入的运算规范，且始终没有实用的兼容挖矿软件，当前的 Pearl 收益就很难用于预测这些显卡的后续收益。[NVIDIA 计算能力对照表](https://docs.nvidia.com/cuda/cuda-programming-guide/05-appendices/compute-capabilities.html)
- **RTX 40 系列。** Ada 支持原生 FP8，但累加行为不同。另一项仍在审议的提案描述了一套用 RTX 4070 Ti SUPER 测试过的 Ada 运算规范。共识验证器和证明系统的相关工作尚未完成。截至 11 月 28 日，该提案仍处于开放状态。我们没有测试 RTX 40 系列显卡。[Ada 设备提案与测试结果](https://github.com/pearl-research-labs/pips/pull/16)

## Pearl 之后，挖 NEB 还能赚钱吗？

试挖的 **4.94 NEB/天** 按矿池入账收益计算，包含尚未达到结算条件的奖励。按这一产量，**币价约为 $0.19/NEB 时，收入刚好覆盖 GPU 电费**。在产量、费率、电费和 Pearl 收益率均保持不变的情况下，要达到 Pearl 的 $2.81 净收益，NEB 币价需约为 **$0.76/NEB**。如果只计已确认的入账收益，这两个价格分别升至约 $0.21 和 $0.85。要计算自己矿机覆盖电费所需的币价，用每日电费除以每天挖到的代币数量即可。

**新矿工会争夺同一份奖励。** 如果原先挖 Pearl 的矿工转挖 NEB，且难度调整后你的入账币量减半，按 $0.442/NEB 计算，这三张卡的每日收入约为 $1.09，扣除板卡电费后为 **每天 $0.16**，其中计入尚未达到结算条件的收益。若插座端多出 60 W 的功耗，每天将多花约 $0.17。净收益如此微薄，关机也是合理的选择。这个情景假定币价和板卡功耗不变。

**产出是否有实际用途，也是值得试挖的独立理由。** Pearl 的软件将矩阵乘法与提供模型服务的挖矿程序结合起来。仅凭传统矿池的支付记录，无法判断是否存在推理需求。NEB 会生成可导出的天文分类模型。NEB 项目在低亮度恒星样本上开展的实验表明，这些模型在训练数据分布之外的适用性有限。两个项目的技术成果都不足以证明有人愿意购买其产出。[Pearl 的挖矿架构](https://github.com/pearl-research-labs/pearl) · [NEB 的科研成果与长期可行性](/articles/neb-blockchain-proof-of-training/)

**如果你已持有 RTX 3070，NEB 值得列入备选。** 切换前，重新核对 Pearl 主网的激活状态、受支持的挖矿软件版本、NEB 挖矿难度，以及实际可成交的买价。连续几天记录已结算奖励和插座端耗电量，同时测量空闲功耗，并对照其他币种的收益。本次测试只用一种 GPU 型号对比两种币。要复现 NEB 部分的测试，请按 [Suprnova 矿池挖矿教程](/articles/how-to-mine-neb/) 操作。
