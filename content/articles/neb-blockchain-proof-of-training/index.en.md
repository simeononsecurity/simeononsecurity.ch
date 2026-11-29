---
title: "Does NEB’s Proof of Training Produce Useful Science?"
date: 2026-11-28
lastmod: 2026-11-28
toc: true
draft: false
description: "Evaluate NEB’s blockchain using its Kepler and TESS models, a failed faint-star control, and the evidence needed for lasting scientific use."
genre: ["Blockchain", "Machine Learning", "Astronomy"]
tags: ["Neural Engine Byte", "NEB proof of training", "Kepler", "TESS", "astronomy classifiers", "proof of useful work"]
cover: "/img/cover/neb-tess-eclipse-control.webp"
coverAlt: "Comparison of 56 eclipse flags on real light curves with 319 flags in the sign-flipped control."
coverCaption: ""
---

Neural Engine Byte (NEB) produces **models available for independent inspection**. Its strongest published test also shows where the model stops helping. On held-out telescope signals, NEB’s Transiting Exoplanet Survey Satellite (TESS) model found 223 of 250 eclipses. On a sample of fainter stars, the same model flagged more eclipses in a noise control than in the real observations. For an astronomer, those results justify testing a free model. For a miner weighing years of electricity, they leave demand for the output unproven. [Project’s TESS experiment and control](https://github.com/SilasEigen/neb/blob/v1.0.11/science/tess-faint/README.md)

## What NEB’s proof of training leaves after a block

**Proof of training** ties eligibility for a mining reward to a calculation on training data. NEB uses whole-number arithmetic so other nodes reproduce the result exactly. A hash function called BLAKE3 turns the result and attempt key into a numerical ticket. Meeting the easier network threshold earns an eligible share. Meeting the stricter block threshold lets the miner propose a block. [NEB share rules](https://github.com/SilasEigen/neb/blob/v1.0.11/spec/shares.md)

NEB mainnet launched on November 18, 2026, with two **classifiers**, small neural networks trained to assign labels to signals. The Kepler model sorts possible planetary transits from false positives. A transit is a dip in a star’s brightness as an object crosses in front. The TESS model sorts eclipse-like signals from junk. Each model has its own weights, the numbers learned during training. Blocks alternate between the two datasets. [Mainnet specification](https://github.com/SilasEigen/neb/blob/v1.0.11/docs/mainnet.md) · [Model architecture](https://github.com/SilasEigen/neb/blob/v1.0.11/spec/nebhash-v2.md)

| From a GPU to a reusable model | What the protocol establishes |
|---|---|
| **Attempt** | A candidate header selects 16 samples. Their training gradient, a proposed adjustment to the weights, helps determine a lottery ticket. |
| **Chain share** | A ticket meeting the network’s share target is eligible for inclusion. A pool’s easier accounting shares serve a separate purpose. |
| **Model update** | A block lists qualifying shares from the prior round. Nodes reproduce their contribution and update the associated weights. An empty list leaves the weights unchanged. |
| **Export** | A node exposes model data through its `getmodel` call. Researchers use snapshots to score separate observations and compare methods. |

The distinction matters for judging the energy bill. At a fixed model state, miners cache exact calculations for individual samples and reuse them in later attempts. More attempts buy more chances to win. They do not imply a proportional increase in learning. Consensus verifies the calculation. **Independent validation** measures scientific value. [Share and update rules](https://github.com/SilasEigen/neb/blob/v1.0.11/spec/shares.md) · [Whitepaper on reuse and assumptions](https://github.com/SilasEigen/neb/blob/v1.0.11/docs/whitepaper.md) · [Node interface](https://github.com/SilasEigen/neb/blob/v1.0.11/spec/node.md)

## Where the astronomy result holds up

The project evaluated its TESS snapshot at **block 11,457** on 1,860 signals held out of training. A rule marking every signal as junk gets 86.6% right because junk dominates the sample. NEB reached 95.0%. The error counts tell a reader more than the headline score. [TESS evaluation and data preparation](https://github.com/SilasEigen/neb/blob/v1.0.11/science/tess-faint/README.md)

| On the held-out signals | Result |
|---|---:|
| **Known eclipses identified** | 223 of 250 |
| **Known eclipses missed** | 27 of 250 |
| **Junk signals flagged for review** | 66 of 1,610 |
| **Share of flags corresponding to a known eclipse** | 223 of 289, about 77% |

On **1,977 fainter stars** processed by a different pipeline, a control exposed a weakness. The team flipped each brightness curve upside down. A genuine dip becomes a peak. Yet the model called 319 signals eclipses on the flipped curves and only 56 on the real curves. Sending every model flag to an astronomer would waste scarce review time on this sample. [Faint-star control](https://github.com/SilasEigen/neb/blob/v1.0.11/science/tess-faint/README.md#the-control)

The project then examined the underlying image pixels to test where a dip originated. Across two runs, the team reported **six eclipsing binaries**, pairs of stars passing in front of one another. Five were already cataloged. Pixel checks supplied the decisive evidence. The separate `neb-sky` program searches more light curves on CPU threads. The project miners also offer this search as an opt-in feature. Mining a block alone does not establish participation in this search. [Project results](https://github.com/SilasEigen/neb/blob/v1.0.11/science/tess-faint/README.md) · [Sky search release](https://github.com/SilasEigen/neb/releases/tag/v1.0.11)

## What would make NEB viable long term?

- **Scientific use.** Give an independent team a frozen model, unseen stars and a fixed review budget. Compare candidates recovered per hour against a conventional classifier or a pixel-first search. Publish misses and false alarms alongside successes. An earlier Kepler test illustrates the risk. In a blind check using the older testnet model at block 1,428, the search recovered 17 known planet signals and the classifier marked nine as planets. [Kepler blind recovery](https://github.com/SilasEigen/neb/blob/v1.0.11/science/kbonus/README.md)
- **Value from the blockchain.** Compare NEB with a conventional training run on the same public data, using the same held-out score and measured wall energy. A reproducible weight history helps an outsider audit a result. A cheaper training run producing equal or better screening would weaken the economic case for mining as the funding mechanism. [NEB whitepaper](https://github.com/SilasEigen/neb/blob/v1.0.11/docs/whitepaper.md)
- **Durable security and funding.** NEB targets one block per minute, started at 20 NEB per block, allocates 5% of subsidy to the project, and halves subsidy every 450,000 blocks. Track independent miners, fee income and continued model use as the subsidy falls. A traded token and a working miner establish neither recurring customers nor resilience against concentrated mining. [Consensus parameters](https://github.com/SilasEigen/neb/blob/v1.0.11/docs/mainnet.md) · [Project’s security assumptions](https://github.com/SilasEigen/neb/blob/v1.0.11/docs/whitepaper.md)

NEB has earned a **research trial**. A long-term mining investment needs stronger evidence. The result worth following is an outside group using a published snapshot to recover more real signals within a fixed budget. To test the network yourself, use the [NEB pool mining guide](/articles/how-to-mine-neb/). To price the experiment, see the [RTX 3070 comparison with Pearl](/articles/neb-vs-pearl-rtx-3070-mining-profitability/).
