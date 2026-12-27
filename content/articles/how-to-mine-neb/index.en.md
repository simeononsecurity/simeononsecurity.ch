---
title: "How to Mine NEB on Linux with an NVIDIA GPU and Suprnova"
date: 2026-11-28
lastmod: 2026-12-27
toc: true
draft: false
description: "Mine NEB on Linux with an NVIDIA GPU. Compare Suprnova, HeroMiners, 2Miners and LuckyPool TLS addresses, fees and payout minimums."
genre: ["GPU Mining", "Linux"]
tags: ["NEB mining", "Neural Engine Byte", "Suprminer", "Suprnova", "RTX 3070", "pool payouts"]
cover: "/img/cover/neb-gpu-pool-payout.webp"
coverAlt: "Three steps in NEB pool mining, from a GPU share to pool credit and a wallet payout."
coverCaption: ""
---

**To mine Neural Engine Byte (NEB) on Linux, give Suprminer your public NEB receiving address and connect to Suprnova’s pooled TLS port, 7806.** The first useful sign is an accepted share in the miner. The second is a worker under the same address on the pool. Three GeForce RTX 3070s passed both checks in our November 2026 test with Suprminer v1.9.63, before the December network upgrade. [Suprnova setup guide](https://neb.suprnova.cc/StartMining.html)

## Key takeaways

- Give the pool only your **public receiving address**. Keep the encrypted wallet file and password on your trusted computer.
- Verify an **accepted share on each selected GPU** and the worker name on Suprnova.
- Compare the [NEB mining pool addresses](#compare-neb-mining-pools) before choosing a backup.
- Follow rewards from **unconfirmed to payable** before counting spendable coins.

## Before you start

- **Hardware and time.** This walkthrough uses x86-64 Linux and an NVIDIA RTX 3070. The pinned miner supports GTX 16 and RTX 20 through 50 series and recommends NVIDIA driver 610 or newer. Allow about 15 to 30 minutes for setup on a working driver, plus time for shares and payment. You need access to a shell and user-writable directories. Run the miner as an ordinary user.
- **Wallet and software.** The NEB project supplies the wallet. Suprnova distributes Suprminer separately. Keep the two downloads in different directories so their checksum files stay separate. [NEB wallet release](https://github.com/SilasEigen/neb/releases/tag/v1.2.0) · [Suprminer release used below](https://github.com/ocminer/suprminer/releases/tag/v1.9.120)
- **Card selection.** Run `nvidia-smi -L` and record the UUID of each GPU reserved for this test. Stop other workloads on those cards first. The shell example below uses one GPU. The pool accepts multiple GPUs under one worker. [Suprminer NEB guide](https://github.com/ocminer/suprminer/blob/v1.9.120/docs/NEB_RELEASE_GUIDE.md)

## 1. Create a wallet and save the receiving address

On a trusted computer, download the **NEB 1.2.0 wallet bundle** for your operating system. For the Linux bundle, the release includes a signing key, a signed checksum list, and an archive signature. Check the key fingerprint against the project’s release instructions, verify the signature and archive, then extract the bundle. The wallet and miner do not need to share a computer. [Wallet release and verification instructions](https://github.com/SilasEigen/neb/blob/v1.2.0/README.md#releases)

The published x86-64 Linux wallet requires **glibc 2.34 or newer**. Check with `getconf GNU_LIBC_VERSION` on the wallet computer. For x86-64 Linux, place the archive, its matching `.sig` and `release-key.asc` from the [NEB 1.2.0 release](https://github.com/SilasEigen/neb/releases/tag/v1.2.0) into one directory. Display the key first.

```bash
gpg --show-keys --with-fingerprint release-key.asc
```

Compare the fingerprint with **EBF3 A9A0 37BC D121 0464 2A30 D7FC 5241 9E25 BBC4** in the project's release instructions. Proceed only on a match. The following checks the archive's detached signature before extracting.

```bash
wallet_archive=neb-1.2.0-linux-x86_64.tar.gz
gpg --import release-key.asc &&
  gpg --verify "$wallet_archive.sig" "$wallet_archive" &&
  tar -xzf "$wallet_archive"
```

From the extracted directory containing `neb-wallet`, use a fresh wallet filename. The project documents the following commands. Skip creation if you already hold a NEB mainnet wallet.

```bash
umask 077
./neb-wallet --wallet wallet.txt new
./neb-wallet --wallet wallet.txt address
```

**Back up the encrypted wallet file and its password.** Copy only the public address beginning with `neb1` to the rig. Suprnova uses the address as your account. The mining password `x` below is a pool placeholder. [NEB wallet documentation](https://github.com/SilasEigen/neb/blob/v1.2.0/docs/testnet.md#wallet) · [Suprnova setup](https://neb.suprnova.cc/StartMining.html)

## 2. Verify Suprminer and check the dataset

Use **Suprminer v1.9.79 or newer** on NVIDIA for the current network. At block 30420 on December 9, 2026, NEB switched to using both Kepler and TESS models in every mining attempt. [Suprminer hard-fork release notes](https://github.com/ocminer/suprminer/releases/tag/v1.9.79)

In a clean directory on the rig, download `suprminer-1.9.120-linux-x86_64.tar.gz` from the [Suprminer v1.9.120 download page](https://github.com/ocminer/suprminer/releases/tag/v1.9.120). The digest below belongs to **this Linux NVIDIA build only**. A failed check means stop before extraction. For another release, obtain the digest for its exact asset. [Published SHA-256 checksum](https://github.com/ocminer/suprminer/releases/download/v1.9.120/suprminer-1.9.120-linux-x86_64.tar.gz.sha256)

```bash
archive=suprminer-1.9.120-linux-x86_64.tar.gz
printf '%s  %s\n' \
  dfd8e43ec85fb52f838008e9ed9acb2d28e5f7f80bd1b03468758d0adfc16362 \
  "$archive" | sha256sum --check --strict - &&
  tar -xzf "$archive" &&
  cd suprminer-1.9.120
```

Set the GPU UUID from `nvidia-smi -L`. Suprminer downloads and verifies `neb-datasets.bin` on first use. For an offline install, copy the **16,087,037-byte mainnet dataset** into the directory containing the binary, or pass `--neb-dataset /path/to/neb-datasets.bin`. The self-test compares GPU results with the CPU reference for both workloads and exits. [Dataset release](https://github.com/SilasEigen/neb/releases/tag/v1.0.1) · [Miner self-test and offline options](https://github.com/ocminer/suprminer/blob/v1.9.120/docs/NEB_RELEASE_GUIDE.md)

```bash
export CUDA_VISIBLE_DEVICES='GPU-REPLACE-WITH-YOUR-UUID'
./suprminer-neptune -a neb -d 0 --neb-test
```

## 3. Connect to the pool and verify the worker

Replace the address below with your receiving address and keep the `.rig01` suffix as a worker label. Start in the foreground so you see connection errors. **Port 7806 uses encrypted pooled mining. Port 7807 selects solo mining**, which has a different payout pattern. [Suprnova ports and settings](https://neb.suprnova.cc/StartMining.html)

```bash
./suprminer-neptune -a neb -d 0 \
  -o stratum+ssl://neb.suprnova.cc:7806 \
  -u YOUR_NEB_ADDRESS.rig01 -p x
```

Here `-a` selects NEB, `-d` selects the visible GPU, `-o` sets the pool endpoint, and `-u` supplies the address and worker name. A successful one-card run shows GPU 0 accepting work and a worker named `rig01` under your address.

For the three-card field test, we exposed three selected UUIDs as a comma-separated list in `CUDA_VISIBLE_DEVICES` and used `-d 0,1,2`. These numbers refer to the visible list in order. All three cards submitted accepted shares. **Check each card’s accepted count**, then paste the public address *without* the worker suffix into [Suprnova’s worker dashboard](https://neb.suprnova.cc/YourStats.html).

### Compare NEB mining pools

Pick a nearby TLS server for shared mining. The operators published these settings as of December 27, 2026. All four example ports completed a TLS handshake. The November field test covered Suprnova. The other pools’ share acceptance and payouts still need a mining trial.

| Pool setup | Pooled TLS address | Pool fee | NEB payout minimum |
|---|---|---|---|
| [Suprnova setup](https://neb.suprnova.cc/StartMining.html) | `stratum+ssl://neb.suprnova.cc:7806` | 1% | 0.01 NEB |
| [HeroMiners setup](https://neb.herominers.com/how-to-mine-neb/) | `stratum+ssl://us2.neb.herominers.com:1120` | 1% | 1 NEB |
| [2Miners setup](https://neb.2miners.com/help#servers-ssl) | `stratum+ssl://us-neb.2miners.com:19494` | 1% | [1 NEB](https://neb.2miners.com/) |
| [LuckyPool setup](https://neb.luckypool.io/how-to-mine) | `stratum+ssl://eu.lproute.com:3370` | 1% | [1 NEB](https://luckypool.io/neb) |

HeroMiners accepts your NEB address as the login without registration. The pool offers shared and solo mining, with hourly NEB payout batches once your payable balance reaches 1 NEB. Use the pooled option for a comparison with the table. [HeroMiners fees and payouts](https://neb.herominers.com/)

To switch pools manually, stop the miner and replace the `-o` value with the destination’s TLS address if the pool supports Suprminer. Follow the pool guide for the address, worker suffix and password format. If the operator lists a different miner, use a release compatible with the December network upgrade. After restarting, wait for an accepted share in the miner log and look up your public address on the new pool’s dashboard. Each pool tracks its own balance. Check your old balance against its payout minimum before switching.

## 4. Follow the first share through payout

These payout checkpoints apply to Suprnova.

| What you see | What to check |
|---|---|
| **Accepted count rises, balance still empty** | A share records work. Suprnova allocates rewards when the pool finds blocks under pay-per-last-N-shares (PPLNS). |
| **Hashrate differs from November results** | Before block 30420, Kepler and TESS ran on alternating blocks at different rates. Compare runs from the same network rules or track pool credits over many blocks. |
| **GPU self-test fails or every share gets rejected** | Check the selected GPU and dataset. Read the first reported mismatch before continuing. |
| **Balance shows unconfirmed NEB** | Suprnova first credits a block at one confirmation and makes the credit payable at 101. |
| **Payable balance reaches 0.01 NEB** | With default settings, look for the next hourly UTC payout batch. Recipients split the network fee. |

Suprnova lists a **1% pool fee** and **0% NEB developer fee** for Suprminer. During the initial subsidy era, 19 of the 20 newly issued NEB per block go to the miner or pool, and one goes to the project under consensus rules. Suprnova keeps block transaction fees. [Pool fees, maturity and payout terms](https://neb.suprnova.cc/)

## Decide whether to keep mining

Stop a foreground trial with **Ctrl+C**. Save the observation times, starting and ending balances, payouts and energy use. A wall meter covers fans and power-supply losses. Those costs matter most when the daily margin is small. For a worked example, see [NEB vs. Pearl profitability on three RTX 3070s](/articles/neb-vs-pearl-rtx-3070-mining-profitability/). For background on Kepler and TESS, see [what NEB’s proof of training produces](/articles/neb-blockchain-proof-of-training/).
