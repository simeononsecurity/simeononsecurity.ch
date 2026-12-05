---
title: "Check Your UniFi Gateway for Post-Quantum Readiness"
date: 2026-12-04
lastmod: 2026-12-05
toc: true
draft: false
description: "Check SSH, TLS 1.3, and WireGuard on a UniFi gateway for post-quantum readiness and fix what fails."
genre: ["Network Security", "Cryptography", "Ubiquiti UniFi"]
tags: ["UniFi", "post-quantum cryptography", "ML-KEM", "WireGuard", "SSH", "TLS 1.3", "network security"]
cover: "/img/cover/unifi-gateway-post-quantum-readiness.webp"
coverAlt: "Editorial illustration of a network gateway beside a hybrid key exchange diagram and a padlock."
coverCaption: ""
---

The NSA published new guidance on December 2, 2026. The agency told national security system owners to accelerate the move to post-quantum cryptography. The same advice fits a home or branch UniFi gateway. Encrypted traffic captured today keeps value if a future quantum computer breaks the key exchange protecting the session. [NSA press release](https://www.nsa.gov/Press-Room/Press-Releases-Statements/Press-Release-View/Article/4662430/nsa-advises-immediate-transition-to-post-quantum-cryptography-to-protect-nation/)

A UniFi gateway exposes three surfaces worth checking: the **SSH management port**, the **HTTPS console**, and **WireGuard tunnels**. Each check takes one command. The results show what the gateway negotiates today, not what a product page promises.

{{< youtube id="G8pQwbvQgXM" enable="true" >}}

## Why hybrid key exchange matters

**Post-quantum cryptography (PQC)** replaces public-key math a large quantum computer would break. **ML-KEM** is the NIST standard for key encapsulation. A **hybrid** handshake combines ML-KEM with a classical algorithm such as X25519. An attacker must break both halves to recover the session key. The classical half still blocks conventional attacks.

**Record now, decrypt later** describes the near-term risk. An adversary stores encrypted traffic today and waits for hardware. Key exchange is the first target. Symmetric ciphers such as **AES-256** lose less margin to Grover's algorithm, so the handshake carries most of the urgency. The hardware model behind the threat is covered in [the quantum computing overview](/articles/the-future-of-quantum-computing-in-cybersecurity/).

## Check 1: SSH key exchange

Enable SSH on the console under **Settings > Control Plane > Console**. Then point an SSH client at the gateway. The verbose handshake prints the server's key exchange list before authentication. *These commands read state and change nothing. Disable SSH after the audit if you enabled the service only for this check.*

```bash
ssh -vv -o BatchMode=yes -o ConnectTimeout=5 root@GATEWAY-IP exit 2>&1 | grep "KEX algorithms"
```

Windows PowerShell uses the same client with a different filter:

```powershell
ssh -vv -o BatchMode=yes -o ConnectTimeout=5 root@GATEWAY-IP exit 2>&1 | Select-String "KEX algorithms"
```

The output carries one `KEX algorithms` line for your client and one for the gateway. **Read the gateway line.** A client line without the hybrid groups describes your workstation, not the gateway.

The **`BatchMode=yes`** flag stops the password prompt. A failed login still completes algorithm negotiation, so the command works without a key on the gateway.

A passing result lists **`mlkem768x25519-sha256`** or **`sntrup761x25519-sha512`**. Both names indicate a hybrid post-quantum key exchange. Record the server build with **`ssh -V`** on the gateway. Current builds such as OpenSSH 10.0 ship the hybrid groups.

```text
debug1: kex: server->client cipher: chacha20-poly1305@openssh.com MAC: <implicit> compression: none
debug1: kex: algorithm: mlkem768x25519-sha256
```

A list with only `curve25519-sha256`, `ecdh-sha2-nistp256`, and similar classical names means the server build lacks PQ support.

The client matters as much as the server. The OpenSSH build shipped with Windows 10 and Windows 11 (9.5) offers no post-quantum key exchange. Run the check from **PuTTY 0.83 or newer**, or from **OpenSSH 10.0 or newer**. *A pass from an old client proves nothing about the server.* [PuTTY 0.83 release announcement](https://lists.tartarus.org/pipermail/putty-announce/2025/000041.html) · [OpenSSH release notes](https://www.openssh.com/releasenotes.html)

## Check 2: TLS 1.3 group on the console

Run this command on the gateway over SSH. Port 443 serves the UniFi OS web interface.

```bash
openssl s_client -connect 127.0.0.1:443 -tls1_3 -brief </dev/null 2>&1 | grep -i "group"
```

A healthy result prints **`Negotiated TLS1.3 group: X25519MLKEM768`**. Some builds report the draft name **`X25519Kyber768Draft00`**. Both use a hybrid construction. A result with only `X25519` or `secp256r1` means the console falls back to a classical group.

```text
Negotiated TLS1.3 group: X25519MLKEM768
```

Run the same command against the gateway IP from an admin workstation to test the full path. The local OpenSSL build must also support the group. **OpenSSL 3.5 and newer enable X25519MLKEM768 by default.** Older versions need `-groups X25519MLKEM768` and fail on the handshake.

## Check 3: WireGuard preshared keys

WireGuard uses Curve25519 for the handshake, and Shor's algorithm breaks Curve25519. An optional **preshared key (PSK)** mixes a 256-bit symmetric secret into the handshake. The handshake still uses Curve25519, so the PSK supplies the quantum resistance. A 256-bit PSK keeps roughly **128 bits of security** under Grover's algorithm.

List every tunnel on the gateway:

```bash
wg show
```

Under each peer, look for the line **`preshared key: (hidden)`**.

```text
interface: wgclt0
  public key: <gateway-public-key>
  private key: (hidden)

peer: <peer-public-key>
  preshared key: (hidden)
  endpoint: 198.51.100.1:51820
  allowed ips: 0.0.0.0/0
```

- **Line present:** the tunnel uses a PSK.
- **Line absent:** the tunnel relies on Curve25519 alone.

UniFi hides the PSK value, which is the correct behavior. Confirm the setting on both ends instead of reading the key.

**Site Magic SD-WAN tunnels do not expose a PSK field** in the UniFi Network interface. A tunnel created by Site Magic carries no PSK, so the leg stays classical until Ubiquiti adds the option.

Manual WireGuard client connections do support a PSK. A UniFi Gateway accepts a **`PresharedKey`** in an uploaded WireGuard configuration file. The manual form exposes a **Pre-Shared Key** field. Set the same key on the peer, save the change, and rerun `wg show`. [UniFi Gateway WireGuard VPN Client](https://help.ui.com/hc/en-us/articles/16357883221015-UniFi-Gateway-WireGuard-VPN-Client)

## Read the results

| Surface | Pass | Fail | Fix |
| --- | --- | --- | --- |
| **SSH** | `mlkem768x25519-sha256` or `sntrup761x25519-sha512` | Classical KEX only | Update UniFi OS and use a modern client |
| **HTTPS** | `X25519MLKEM768` | `X25519` or `secp256r1` only | Update UniFi OS, test with OpenSSL 3.5 or newer |
| **WireGuard** | `preshared key: (hidden)` present | No PSK line | Add a PSK on both peers, or wait for Site Magic support |

*Store the date, UniFi OS version, and raw command output with each result.*

## What a pass does not cover

**Key exchange is one job.** Hybrid ML-KEM protects session confidentiality. The certificate chain still uses RSA or ECDSA, and a future quantum attacker would forge those signatures. Post-quantum certificate chains are not in general use, so this gap stays open across the industry. The [post-quantum migration guide](/articles/post-quantum-cryptography-rsa-migration/) covers FIPS 203, FIPS 140-3 validation, and certificate migration. Plan a separate migration for certificates, firmware validation, and hardware roots of trust. The NSA guidance calls out firmware signatures as a long-lived exposure.

**Tunnel payloads often carry a second encryption layer.** HTTPS, SSH, and TLS-based applications re-encrypt traffic inside WireGuard. The exposure sits in cleartext protocols on the tunnel, such as unencrypted file shares or HTTP admin pages.

**The checks cover the management plane.** SSH and HTTPS protect admin access. Site-to-site traffic needs its own inspection, which is why the WireGuard check belongs in the same pass.

**Firmware changes the answer.** A UniFi OS update swaps the OpenSSH, OpenSSL, and WireGuard builds underneath these checks. Recheck after each major release instead of trusting an old result.

## Do this next

1. **Record a baseline.** Save the three command outputs with the gateway model, UniFi OS version, and date.
2. **Update the gateway.** Install the current UniFi OS release before buying replacement hardware. Some older releases fail the SSH check.
3. **Disable SSH when finished.** Turn the service off if you enabled it only for this audit.
4. **Update admin clients.** Move SSH access to PuTTY 0.83 or newer, OpenSSH 10.0 or newer, or a current Linux distribution.
5. **Add PSKs to manual tunnels.** Set the same key on both WireGuard peers and confirm the `preshared key` line appears.
6. **Track the Site Magic gap.** Open a request with Ubiquiti and record the missing PSK option in your risk register.
7. **Recheck on a schedule.** Run the three commands after every firmware change and at least once a quarter.

The gateway either negotiates a hybrid group or it does not. The commands give a direct answer, and the answer fits in a change record.

## References

- [NSA: Immediate transition to post-quantum cryptography](https://www.nsa.gov/Press-Room/Press-Releases-Statements/Press-Release-View/Article/4662430/nsa-advises-immediate-transition-to-post-quantum-cryptography-to-protect-nation/)
- [PuTTY 0.83 release announcement](https://lists.tartarus.org/pipermail/putty-announce/2025/000041.html)
- [OpenSSH release notes](https://www.openssh.com/releasenotes.html)
- [Ubiquiti: Connecting to UniFi with Debug Tools and SSH](https://help.ui.com/hc/en-us/articles/204909374-Connecting-to-UniFi-with-Debug-Tools-SSH)
- [Ubiquiti: UniFi Gateway WireGuard VPN Client](https://help.ui.com/hc/en-us/articles/16357883221015-UniFi-Gateway-WireGuard-VPN-Client)
- [WireGuard protocol](https://www.wireguard.com/protocol/)
- [Crosstalk Solutions: Is Your UniFi Gateway Post-Quantum Ready?](https://www.crosstalksolutions.com/unifi-post-quantum-check/)
