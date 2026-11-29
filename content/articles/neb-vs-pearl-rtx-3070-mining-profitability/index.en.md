---
title: "NEB vs. Pearl Mining Profitability on Three RTX 3070s"
date: 2026-11-28
lastmod: 2026-11-28
toc: true
draft: false
description: "Compare NEB pool credits with a same-card Pearl estimate at $0.115/kWh. See the break-even NEB price and what Pearl’s FP8 proposal means for RTX 30 and 40."
genre: ["GPU Mining", "Cryptocurrency"]
tags: ["NEB vs Pearl", "RTX 3070 profitability", "Neural Engine Byte", "Pearl FP8", "GPU electricity cost", "Ada Lovelace"]
cover: "/img/cover/neb-pearl-3070-daily-margin.webp"
coverAlt: "Daily GPU margins for three RTX 3070s, with NEB credits on the left and the Pearl estimate on the right."
coverCaption: ""
---

Pearl had the **higher estimated daily GPU margin** on our three RTX 3070s. At $0.115/kWh, the Neural Engine Byte (NEB) trial worked out to **$1.01 per day after GPU electricity**, or **$1.25** if all unconfirmed rewards matured. The same cards on Pearl (PRL) modeled at **$2.81 per day**. NEB covered board power in this trial, enough to justify a second look if Pearl mining becomes uneconomic. The margin excludes the purchase price of the cards.

## What three RTX 3070s earned on NEB

At **7:38 p.m. Central, November 28, 2026**, the Suprnova test was about 22.13 hours old. One worker represented all three cards. Suprnova’s account API showed **3.17454 NEB paid, 0.86145 NEB confirmed and awaiting payout, and 0.51558 NEB unconfirmed**.

The pool API’s `totalBalance` of 4.03599 NEB includes past payouts. Adding immature credits brings the pool account to 4.55157 NEB earned to date. These credits also cover two brief setup runs immediately before the timed session. [Suprnova payout terms](https://neb.suprnova.cc/) · [Pool API documentation](https://neb.suprnova.cc/API.html)

We valued the credits at **$0.442 per NEB**, the pool’s SafeTrade NEB/USDT quote, using USDT at dollar parity. The feed reported about 14,049 USDT in trailing 24-hour volume. A last trade gives a valuation. The sell price available for a particular quantity depends on bids, spread and fees. No sale forms part of this test. [Suprnova price feed](https://neb.suprnova.cc/api/pools/neb/price) · [NEB market listings](https://hashrate.no/coins/NEB/markets)

| USD per day, three cards | NEB, confirmed / incl. unconfirmed | Pearl estimate |
|---|---:|---:|
| **Gross before fees** | Unmeasured | $3.67 |
| **After pool and miner fees** | $1.93 / $2.18 | $3.56 |
| **GPU electricity** | $0.93 | $0.75 |
| **Margin after GPU electricity** | **$1.01 / $1.25** | **$2.81** |

Figures use unrounded inputs. **Pearl led by $1.55 per day across the rig** even counting immature NEB, a 55% shortfall relative to Pearl. Paid and pending credits already reflect Suprnova’s 1% pool fee. Suprminer charges 0% on NEB. Across 7,837 telemetry readings the cards averaged 336.9 W combined, about 8.09 kWh per day. Each card ran under a 120 W power limit. [Suprnova pool terms](https://neb.suprnova.cc/)

## How we estimated Pearl on the same cards

Immediately before the switch, the miner reported **70.22, 70.25 and 70.23 TH/s**, drawing **89.6, 93.6 and 88.7 W**. We multiplied the total 210.70 TH/s by Hashrate.no’s spot revenue of $0.0174 per TH/s per day, applied LuckyPool’s 1% fee and SRBMiner 3.9.0’s 2% Pearl developer fee, then subtracted power. The unit TH/s belongs to Pearl’s workload. Comparing Pearl TH/s directly with NEB MH/s would give a meaningless ratio. [Pearl rate](https://hashrate.no/coins/PRL) · [LuckyPool terms](https://pearl.luckypool.io/) · [SRBMiner 3.9.0 fee table](https://github.com/doktor83/SRBMiner-Multi/blob/3.9.0/README.md)

| Reproduce the comparison | Calculation |
|---|---|
| **NEB daily equivalents** | Credited NEB × 24 ÷ 22.13 hours × $0.442 |
| **Pearl revenue after fees** | 210.70 × $0.0174 × 0.99 × 0.98 |
| **Electricity per day** | Board watts ÷ 1,000 × 24 × $0.115 |

**These figures describe different evidence.** NEB uses observed pool credits scaled to a day. Pearl uses pre-switch readings and a later market rate. Neither column reports a simultaneous 24-hour payout, a sustained crossover or a wall-meter profit. Host power, cooling, power-supply losses, hardware costs, payout charges and selling costs sit outside the margin. Pearl’s optional merged-mining proceeds also sit outside the comparison. [Pearl pool options](https://pearl.luckypool.io/) · [Pearl mining setup and economics](/articles/pearl-prl-mining-guide-2026/)

## What Pearl’s FP8 migration means for RTX 30 and 40

As of November 28, **Pearl had activated FP8 on testnet**. The consensus change merged on November 26 left the mainnet activation height unset. FP8 here means eight-bit floating-point matrix operations with specific rounding behavior. The rules incorporated two arithmetic profiles, H100 and B200. A GPU’s ability to do some FP8 math does not by itself produce results accepted under either profile. [Merged Pearl consensus change](https://github.com/pearl-research-labs/pearl/pull/528) · [Verifier device profiles](https://github.com/pearl-research-labs/pearl/blob/adbfbbac351311859f7f662060f40ef6e57fe109/zk-pow/src/v4/api/public_params.rs)

- **RTX 30 series, including our 3070.** Ampere lacks native FP8 Tensor Core operations. If mainnet activates the merged profiles and a practical compatible miner never appears, today’s Pearl revenue is a poor forecast for these cards. [NVIDIA compute capability tables](https://docs.nvidia.com/cuda/cuda-programming-guide/05-appendices/compute-capabilities.html)
- **RTX 40 series.** Ada supports native FP8, with different accumulation behavior. A separate open proposal describes an Ada profile tested against an RTX 4070 Ti SUPER. Consensus verifier and proof-system work were still outstanding. The proposal was still open on November 28. We did not test an RTX 40 card. [Ada device proposal and test results](https://github.com/pearl-research-labs/pips/pull/16)

## Is NEB the next profitable coin after Pearl?

The trial’s **4.94 NEB/day** counts pool credits including immature rewards. At this yield, **GPU electricity broke even near $0.19/NEB**. Matching Pearl’s $2.81 margin required approximately **$0.76/NEB**, with yield, fees, electricity and Pearl’s rate fixed. Using confirmed credits alone moves these prices to about $0.21 and $0.85. For your rig, divide daily power cost by coins earned per day for the electricity break-even price.

**New miners would compete for the same rewards.** If former Pearl miners join NEB and your credited coin yield halves after difficulty adjusts, $0.442/NEB gives roughly $1.09 of revenue and **$0.16/day** after board power on these three cards, counting immature credits. An extra 60 W at the wall would cost about $0.17/day. At such a narrow margin, switching off is a credible alternative. This scenario holds the quote and your board power fixed.

**Usefulness gives a separate reason to run a test.** Pearl’s software pairs matrix multiplication with a model-serving miner. A conventional pool payout alone tells you nothing about demand for inference. NEB produces exportable astronomy classifiers. Its own faint-star experiment exposed a limit on their usefulness outside the training distribution. Neither project’s technical result establishes a buyer for the output. [Pearl’s mining architecture](https://github.com/pearl-research-labs/pearl) · [NEB’s scientific results and long-term viability](/articles/neb-blockchain-proof-of-training/)

**For an existing RTX 3070 owner, NEB belongs on the fallback list.** Recheck Pearl’s mainnet activation, supported miner versions, NEB difficulty and a sellable bid before switching. Measure settled rewards and wall energy over several days alongside idle power and competing coins. This test compares two coins on one GPU model. To reproduce the NEB side, follow the [Suprnova mining walkthrough](/articles/how-to-mine-neb/).
