---
title: "Linux+ XK0-006 Troubleshooting"
date: 2025-01-01
lastmod: 2026-12-31
toc: true
draft: false
description: "Master Linux troubleshooting for the CompTIA Linux+ XK0-006 exam. Diagnose storage, network, DNS, CPU, memory, authentication, boot, service, and package problems with real commands."
genre: ["CompTIA Linux+ Course", "Linux Troubleshooting", "System Administration", "Performance Tuning", "Network Diagnostics", "Boot Recovery", "Linux Certification", "DevOps", "IT Support", "Diagnostics"]
tags: ["CompTIA Linux+", "XK0-006", "troubleshooting", "fsck", "journalctl", "systemctl", "tcpdump", "dig", "top", "htop", "boot failures", "GRUB", "DNS", "performance", "storage", "network connectivity"]
cover: "/img/cover/comptia-linux-troubleshooting-workflow-illustration.webp"
coverAlt: "An illustration showing a modern computer setup with terminal commands related to Linux troubleshooting, including network connectivity and performance graphs, against a dark background."
coverCaption: "Master Linux Troubleshooting for the XK0-006 Exam"
---

[Click Here to Return To the CompTIA Linux+ Course Page](/linux-plus-start/)

**Troubleshooting** is **22%** of the **CompTIA Linux+ XK0-006** exam. Use a structured method to diagnose storage, network, performance, authentication, boot, and service problems. The commands are examples for a disposable lab. Confirm their behavior on your distribution before applying a repair.

## Troubleshooting Methodology

Work every problem the same way so you fix the cause, not the symptom:

1. **Identify the problem** and gather information
2. **Establish a theory** of probable cause
3. **Test the theory** to confirm or reject it
4. **Plan and implement** a fix
5. **Verify** full functionality
6. **Document** findings and lessons learned

Example: a website returns 502 errors. You theorize the backend is down, test with `systemctl status app`, see it failed, read `journalctl -u app`, find a config typo, fix it, restart, and confirm the site loads.

## Measure a missed target (5.1)

A checkpoint system completes 990 of 1,000 scheduled checks successfully in a week. Its **service-level indicator (SLI)** is 99% success. The **service-level objective (SLO)** requires 99.5% for the same week, so the system missed the target by five successful checks. A **service-level agreement (SLA)** defines separate commitments and any remedies. Check the agreement’s measurement window before declaring a breach.

**Alert exercise.** Suppose a health check runs once per minute and three consecutive failures trigger an alert. The monitor records failures at 09:01 and 09:02, a success at 09:03, then failures at 09:04, 09:05 and 09:06. When should the operator receive a notification?

*Expect the alert to trigger at 09:06 because the success reset the count.* Match raw events against aggregated logs, the threshold decision, notification delivery and receipt. If the receiver has no message, test the delivery path before changing the threshold.

## Storage Troubleshooting

```bash
df -h                  # which filesystem is full
df -i                  # inode exhaustion (many tiny files)
du -sh /var/* | sort -h # find the largest directories
lsblk                  # confirm devices and mounts
sudo fsck /dev/sdb1    # check and repair ext filesystems (unmounted)
sudo xfs_repair /dev/sdb1   # repair XFS
```

A full **/boot** stops kernel updates, so clear old kernels. *A filesystem that remounts read-only usually points to disk errors, which you confirm in `dmesg` and the SMART data from `smartctl`.* Check LVM with **pvs**, **vgs**, and **lvs**.

### Separate write failures (5.2)

**Compare directory usage with filesystem usage.** The `*` in `/var/*` normally skips hidden names. On Linux with GNU `du`, `du -axh --max-depth=1 /var` includes hidden entries and stays on one filesystem. The `/var` total includes its descendants. Check access errors and compare the same filesystem in `df`. After a file's last directory link is removed, an open reference still keeps its storage allocated. A directory scan misses that file. [GNU `du` reference](https://www.gnu.org/software/coreutils/manual/html_node/du-invocation.html) and [Linux file unlink behavior](https://man7.org/linux/man-pages/man2/unlink.2.html)

| Symptom | Evidence before repair |
|---|---|
| **Only one user fails** | Compare user and group quotas with free blocks and inodes |
| **Every writer fails** | Check mount flags and kernel I/O errors before assuming a permission problem |
| **A file changes unexpectedly** | Compare the content with a trusted copy and check device errors. Preserve the affected data before repair. |
| **An expected mount is missing** | Compare device identity, filesystem type, boot configuration and driver availability |

*Use the repair commands above only as separate examples for verified, unmounted filesystems with recoverable backups.* If hardware errors continue, stop writes and prioritize recovery of the original data.

## Network Connectivity

```bash
ping -c4 8.8.8.8          # is the network reachable
ip route                  # is there a default gateway
ip addr                   # does the interface have an address
traceroute example.com    # where does the path break
mtr example.com           # continuous path quality
ss -tulpn                 # what is listening locally
sudo tcpdump -i eth0 port 443   # capture traffic for analysis
```

Work up the stack: link, address, gateway, DNS, then application.

### Diagnose an intermittent link (5.3)

A workstation loses access after a lease renewal. **Start at the interface** and compare the last working state with the current one.

1. **Link down.** Check carrier, cable or virtual attachment, negotiated speed and duplex. For a bond, inspect member state and switch configuration.
2. **Link up.** Compare the DHCP lease, subnet prefix and gateway. A wrong prefix sends remote traffic toward local neighbors instead of the gateway.
3. **Changing address ownership.** Compare lease records, neighbor mappings and authorized hardware addresses. Duplicate IP assignments, failover and MAC spoofing require different responses. A changed mapping alone proves no intent.
4. **Only one application fails.** Compare the listening address, host firewall policy and service logs from the same time window. Test each address family separately.

*If a fixed-address device and a DHCP client claim one address, correct the allocation conflict and verify stable ownership after renewal.*

### Explain a changed address mapping (5.3)

Three tickets report a brief connection failure. In each, compare the affected VLAN, time window, approved device inventory and service recovery. Decide which record supports a repair and which needs escalation.

| Supplied records | Decision |
|---|---|
| DHCP granted a workstation an address already configured on a printer. Two saved neighbor records show the same IPv4 address with different MAC addresses. | Treat it as a duplicate allocation. Correct the conflicting assignment, then check the new lease, stable neighbor mapping and restored service. |
| The gateway virtual IP and virtual MAC stay the same. The switch learns the virtual MAC on the standby router's approved port immediately after a scheduled VRRP failover. | The topology change matches the approved failover. Confirm the new active router and service reachability. |
| The switch learns a known server MAC on an unassigned access port. No approved failover or move explains the change. | Preserve the switch, lease and host records and escalate a suspected identity conflict. A single port-learning event cannot establish deliberate spoofing. |

Record the observed address-to-MAC mapping separately from the switch's observed MAC-to-port mapping. They answer different questions. Verify authorized owners before asking for a change to an address, port policy or device configuration. [IPv4 address conflict detection](https://www.rfc-editor.org/rfc/rfc5227.html) · [VRRP virtual router MAC address](https://www.rfc-editor.org/rfc/rfc9568.html#section-7.3)

## DNS Resolution

```bash
dig example.com           # full query detail
dig +short example.com    # just the answer
nslookup example.com
host example.com
cat /etc/resolv.conf      # which resolvers are configured
cat /etc/nsswitch.conf    # hosts: files dns order
resolvectl status         # systemd-resolved view
```

*If an IP test works but a name test fails, investigate name resolution. Check `/etc/hosts`, the `hosts` order in `/etc/nsswitch.conf`, resolver settings, and the target name before naming DNS as the cause. A blocked ICMP response alone does not establish application failure.*

## CPU and Memory Performance

```bash
uptime                # load average over 1, 5, 15 minutes
top                   # live CPU and memory by process
htop                  # interactive version
vmstat 1 5            # CPU, memory, IO, and swap activity
free -h               # memory and swap usage
sar -u 1 5            # historical CPU stats
```

**Match the incident window.** `sar -u 1 5` takes five live CPU samples one second apart. To review a past slowdown, read the saved sysstat activity file for the relevant date with `sar -u -f FILE`, replacing `FILE` with the archive path. A missing archive leaves the earlier interval unverified. [Sysstat `sar` reference](https://github.com/sysstat/sysstat/blob/master/man/sar.in)

**Load average** includes runnable tasks and tasks waiting in uninterruptible sleep. A load of 4.0 on a four-core host needs context. Compare CPU use, I/O wait, latency, and baseline before deciding whether the host is healthy. When memory is exhausted, the **OOM killer** might terminate a process and log an event in `journalctl -k`. Heavy swap use calls for memory and workload investigation.

Find and stop a runaway process:

```bash
ps aux --sort=-%cpu | head     # top CPU consumers
ps aux --sort=-%mem | head     # top memory consumers
kill -15 <pid>                 # ask it to stop
kill -9 <pid>                  # force it if needed
```

## Authentication and Access

**Distinguish password state from account expiry.** For another local user, use approved administrator access. `passwd -S` shows password state and password aging fields. Read `chage -l` for the separate account expiration date. [Shadow account aging reference](https://github.com/shadow-maint/shadow/blob/master/man/chage.1.xml)

```bash
passwd -S alice           # account status (locked, expired)
sudo faillock --user alice # failed-login lockouts
chage -l alice            # password aging
ls -ld ~/.ssh             # must be 700
ls -l ~/.ssh/authorized_keys   # must be 600
```

*SSH refuses keys when `~/.ssh` or `authorized_keys` permissions are too open, so fix them first.* PAM misconfigurations in **/etc/pam.d/** can lock everyone out, so test changes in a second session.

**Check the affected account's home directory.** The `~` in the examples refers to your current shell user. Modes `700` for `.ssh` and `600` for `authorized_keys` are conservative defaults. OpenSSH `StrictModes` checks ownership and unsafe write access along the path. [OpenSSH server reference](https://github.com/openssh/openssh-portable/blob/master/sshd.8)

## Logs

```bash
ls /var/log/                       # syslog, secure, messages, journal
journalctl -u sshd                 # one service
journalctl -b                      # since last boot
journalctl -p err --since "1 hour ago"
journalctl -k                      # kernel messages
```

Make the journal persistent by creating `/var/log/journal` and running `systemctl restart systemd-journald`.

## Boot Failures

```bash
# At the GRUB menu, edit the kernel line and append:
systemd.unit=rescue.target     # minimal single-user shell
systemd.unit=emergency.target  # even more minimal

# Rebuild a missing initramfs:
sudo dracut --force                 # Red Hat family
sudo update-initramfs -u            # Debian/Ubuntu

# Repair GRUB:
sudo grub2-mkconfig -o /boot/grub2/grub.cfg
```

A failed `/etc/fstab` mount might delay boot, fail only that mount, or trigger emergency mode. Check the unit, `nofail` and timeout options, and logs. Repair the entry in a recovery session, test with `mount -a`, and reboot only after confirming the intended mount behavior.

## Service and Package Failures

```bash
systemctl status app          # current state and recent logs
journalctl -u app -n 50       # last 50 log lines
systemctl cat app             # show the unit file
systemctl daemon-reload       # after editing a unit
```

Fix package problems:

```bash
sudo dnf clean all && sudo dnf makecache    # rebuild dnf cache
sudo apt clean && sudo apt update           # rebuild apt index
sudo dpkg --configure -a                    # finish interrupted installs
```

### Locate the failure stage (5.2)

| Last confirmed event | Next check |
|---|---|
| **No power indication** | Confirm power delivery and management-controller health before debugging Linux |
| **Firmware completes** | Inspect boot order and the GRUB entry for the selected kernel and early boot image |
| **Kernel panic** | Preserve the console message. Compare the selected kernel, image integrity and storage drivers with a known-good boot. |
| **System starts but stays unreachable** | Use the console to compare local service state with address, route and firewall evidence |
| **Unit fails at launch** | Check executable path, service account, working directory and `PATH` against the interactive shell |
| **Application exits unexpectedly** | Separate a segmentation fault from an out-of-memory kill using the recorded signal and kernel events |
| **Package transaction fails** | Check dependency versions, enabled sources and conflicts before refreshing caches |

**Checkpoint.** A service runs from a terminal but fails under systemd with a missing helper. The helper exists in the operator’s private binary directory. Check the service’s search path and access rights. *Use an approved installation path for the service and retest under the service identity.*

**A frozen application or a frozen host?** If the console responds and other services work, compare the affected worker’s process state and completed requests over two intervals. A worker stuck in uninterruptible sleep during repeated storage errors points toward an I/O wait. If the console and unrelated services also stall, check host memory pressure, device errors and controller events before blaming one worker.

## Security Anomalies

Investigate signs of compromise:

```bash
find / -perm -4000 -type f 2>/dev/null   # unexpected SUID binaries
sudo crontab -l ; ls /etc/cron.*          # unauthorized cron jobs
ss -tunp                                  # suspicious connections
last ; lastb                              # login and failed-login history
```

*A new SUID root binary, an unknown cron job, or an outbound connection to an odd port all warrant a deeper investigation.*

### Distinguish security failures (5.4)

An application loses access after a data move. **Check the effective service identity**, directory traversal permissions, ACL mask and file attributes first. Next compare the SELinux context with the expected path label, examine policy denials and check relevant Booleans. A denial immediately after a move points toward a label mismatch if the old and new paths require different types.

**Patch check.** A repository reports no updates while an advisory names a newer fixed build. Verify distribution release, enabled repository, signature status and exclusions. Compare installed packages with the advisory and confirm the running service uses the corrected build. Review listeners for unintended exposure.

*If only older clients fail, compare supported TLS versions and ciphers before altering the server policy.* Update incompatible clients instead of reintroducing obsolete protocols.

## Separate telemetry, link symptoms, and TLS failures (5.1, 5.3–5.5)

SNMP agents expose managed values using a management information base (MIB). An agent-based monitor queries the host or receives configured notifications. Agentless monitoring uses protocols or remote interfaces without a local monitoring agent. A webhook sends an event to a configured receiver. Verify source authentication, delivery, timestamps, and failure handling.

High latency is delay; jitter is variation in delay. Packet loss and unstable latency can affect voice and interactive services even when average bandwidth looks adequate. A wrong MTU can cause large packets to fail while small pings succeed. Bonding errors can cause asymmetric paths or degraded throughput. For dual-stack issues, test IPv4 and IPv6 routes and DNS separately.

TLS certificate errors involve trust, name, validity period, chain, or revocation status. Cipher negotiation errors involve the protocol versions and cipher suites supported by both endpoints. Record the exact error and negotiated parameters before changing policy. Do not solve a certificate warning by disabling verification.

### Distinguish SNMP polls, traps, and informs

A poll is manager-initiated. An SNMP trap is an agent-initiated notification with no acknowledgement requirement. An inform is an agent notification that expects an acknowledgement and supports retry behavior. When an alert is missing, verify the manager address, SNMP version and authentication, firewall path, timestamp, and event mapping.

## Explain a slow service (5.5)

A file service normally responds in 40 ms. During a slowdown the same request takes 900 ms. **Compare measurements from the same interval and workload** before selecting a repair.

| Observation | Next distinction |
|---|---|
| **High load, little CPU use** | Compare blocked tasks, I/O wait and disk latency. If local reads stay fast, inspect remote storage and its network path. |
| **High CPU and runnable queue** | Compare per-core saturation with worker counts and context switching before adding concurrency. |
| **Growing memory and swap activity** | Track each worker across repeated equal workloads. Continued growth after idle periods suggests a leak. Check for out-of-memory events. |
| **Slow terminal or random timeouts** | Compare the local console with the remote session, then check packet drops, jitter, throughput and disconnects. |
| **Slow startup** | Match unit activation and dependency timing with hardware errors and storage availability. |
| **Many failed logins** | Compare authentication latency and source patterns with scheduled clients and recent credential changes. |

**Worked diagnosis.** Local file reads still take 40 ms, CPU use stays low and workers block only on a remote share. Prioritize the share and its network path. Compare a second authorized client with the first to separate a single-client fault from a shared problem.

*Repeat the same read after repair and compare response time, blocked tasks and error counts with the baseline.* Record the remaining uncertainty if only one client was available.

## Compare Symptoms Before Replacing a Component (5.2 to 5.5)

| Symptom | Evidence to collect first |
|---|---|
| A server fails to power on | Compare the expected power source, management controller status and front-panel indications under site procedure. If the machine powers on but the kernel fails, collect the console and boot error before assuming a hardware fault. |
| A mounted filesystem refuses writes | Check free space, inode use, quotas, the active mount's read-only state and the service identity's permissions. A remount after a disk error requires investigation and backup status before changing access. |
| A client loses network access after a move | Verify link negotiation, interface and address settings, DHCP lease, route and expected resolver. Compare a ping result with the approved service check. A host that ignores ICMP might still serve the application. Check for duplicate addresses before assigning a new static address. |
| A remote login works for one client version only | Compare client logs, accepted identity, network path and server policy. Distinguish an unsupported protocol or cipher from a certificate trust problem or account denial. Check the exact error before changing security settings. |
| A service runs but users report long waits | Compare the service's response time and throughput with a known workload baseline. Measure per-core CPU saturation, runnable and blocked tasks, context switches, memory pressure and storage latency. Use a second approved observation point to check whether the slowdown is local or shared. |

Record the failing step, the observation that ruled out your first guess and the metric that improved after an authorized fix. Keep a separate follow-up for any baseline you cannot reproduce.

## Next Steps

Troubleshooting ties the course together. Revisit [Linux System Management](/linux-plus/linux-system-management/) for the administration commands, [Linux Security](/linux-plus/linux-security/) for hardening, and [Scripting, Containers, and Automation](/linux-plus/scripting-containers-automation/) to automate fixes.

Return to the [CompTIA Linux+ Course](/linux-plus-start/) and confirm your readiness with the [CompTIA Linux+ Practice Test](/linux-plus-practice-test/).
