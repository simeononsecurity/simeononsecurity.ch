---
title: "CompTIA Linux+ XK0-006: Admin Labs and Audit Cases"
date: 2025-01-01
lastmod: 2027-01-01
toc: true
draft: false
description: "Study 29 Linux+ XK0-006 objectives with Ubuntu labs, Python automation, NetworkManager package evidence, and audit cases on patches, exposure, and media sanitization."
genre: ["CompTIA Linux+ Course", "Linux Certification", "System Administration", "Linux Security", "Shell Scripting", "CompTIA Certification", "DevOps", "Container Technologies", "Linux Troubleshooting", "Open Source"]
tags: ["CompTIA Linux+", "XK0-006", "Linux", "system administration", "shell scripting", "bash", "security", "containers", "Docker", "Kubernetes", "automation", "troubleshooting", "file systems", "permissions", "networking", "CompTIA certification", "open source"]
course_landing: true
course_keywords: ["Linux+", "Linux security", "Linux Kernel", "SELinux"]
cover: "/img/cover/comptia-linux-plus-xk0-005-study-guide-illustration.webp"
coverAlt: "A digital illustration of a modern Linux server environment featuring a server rack with glowing components, network cables, and a monitor showing system tools. The background is dark with vibrant blue and green accents."
coverCaption: "Master CompTIA Linux+ and Advance Your Linux Administration Skills"
---


**CompTIA Linux+ v8 uses exam XK0-006.** This course follows its five domains. The former XK0-005 exam used four domains with different weights. Use the [final XK0-006 version 5.0 objectives](https://lecbyo.files.cmp.optimizely.com/download/90b9ac985c0e11f0b004a2a93c999a21) as the study checklist for commands and scenarios beyond the lesson exercises.

The [version 3.0 draft](https://lecbyo.files.cmp.optimizely.com/download/4ae79a48529711f08baa4a1390fb0d85) remains available for historical reference.

You need a disposable Linux virtual machine, a non-root account with authorized sudo access, a snapshot, and a terminal. The examples use Debian or Ubuntu where noted. Package names and service units differ by distribution. Never practice partitioning, firewall changes, or account lockout on a production host. Record commands, output, changes, and rollback in a private lab log.

| XK0-006 domain | Weight | Lesson | Evidence to produce |
|---|---:|---|---|
| 1. System Management | 23% | [System Management](/linux-plus/linux-system-management/) | Storage and network inventory, backup and restore result |
| 2. Services and User Management | 20% | [Services and User Management](/linux-plus/services-user-management/) | Least privilege account, service state, logs, and container result |
| 3. Security | 18% | [Linux Security](/linux-plus/linux-security/) | Permission and firewall checks with denied and allowed tests |
| 4. Automation, Orchestration, and Scripting | 17% | [Automation and Scripting](/linux-plus/scripting-containers-automation/) | Repeatable script, test output, and rollback |
| 5. Troubleshooting | 22% | [Linux Troubleshooting](/linux-plus/linux-troubleshooting/) | Symptom, hypothesis, evidence, repair, and verification |

## Exact beginner lab setup

Use [Canonical Multipass](https://canonical.com/multipass/docs/stable/how-to-guides/install-multipass/) on Windows, macOS, or Linux. Install it from Canonical's linked release or package route and open your normal terminal: PowerShell on Windows, Terminal on macOS, or a shell on Linux. If installation requires administrator approval on a managed computer, use an approved device or ask its owner. The VM uses a virtual network which may reach other systems. Keep only fictional data in it and do not scan outside the VM.

Run these commands on the host terminal, one at a time:

```text
multipass version
multipass find
multipass launch 24.04 --name linuxplus-lab --cpus 2 --memory 4G --disk 20G
multipass info linuxplus-lab
multipass shell linuxplus-lab
```

The `find` output should list `24.04` as an Ubuntu LTS image. `info` should show a running instance, release, CPU and memory allocation, and an image hash reported by Multipass. The displayed image hash identifies the fetched image in the manager. It is not a manually verified ISO checksum. Do not claim a manual SHA-256 comparison unless you download and verify a separate image yourself. If the launch fails, use `multipass info linuxplus-lab` to see whether an instance was created before retrying. Do not launch another instance with the same name.

Inside the VM, the prompt changes. Run:

```bash
cat /etc/os-release
id
sudo -v
sudo -l
mkdir -m 700 -p "$HOME/linuxplus-lab/evidence"
ip -brief address
```

Expect Ubuntu 24.04 in `/etc/os-release`, a non-root user from `id`, and an authorized sudo route in `sudo -l`. The exact network interface and address vary, so record the observed values rather than using `eth0` by assumption. Keep evidence under the private folder. Do not paste passwords into the log. If `sudo -v` fails, stop the privileged exercises and use the read-only study route.

Type `exit` to return to the host. If your Multipass driver supports snapshots, stop the VM and create a named baseline:

```text
multipass stop linuxplus-lab
multipass snapshot linuxplus-lab --name linuxplus-base
multipass start linuxplus-lab
```

Snapshots are not available on every backend, including AppleVZ. Check `multipass help snapshot` and the result rather than assuming success. The portable reset is to save only your text evidence outside the VM, then delete the named disposable instance and relaunch the same `24.04` image. `multipass delete --purge linuxplus-lab` permanently removes that VM and its files. Run it only when you have saved the work you need. [Multipass snapshot and restore guidance](https://canonical.com/multipass/docs/stable/reference/command-line-interface/snapshot/) explains supported behavior.

## Self-check rubric

For each of the five domain lessons, score one point for the baseline, one for an exact task and expected result, one for observed output, one for a controlled fault and diagnosis, and one for cleanup or rollback. A lesson passes at 5 of 5. A `not run` result records a gap, not a pass. If you have no reviewer, hide the worked example, perform the task, then compare your evidence with its expected result. Redo the task after a reset if any item is missing. The full XK0-006 objectives include more subjects than these five checkpoints, so use the official PDF for additional study.

## Work Through One Lab System

Start from a clean snapshot named `linuxplus-base`. Create a private evidence directory outside shared or public web roots. Record the distribution and release with `cat /etc/os-release`, the kernel with `uname -r`, your identity with `id`, and the network with `ip -brief address`. Treat these observations as your baseline.

1. **System Management:** identify mounts and free space with `lsblk -f` and `df -h`. Create a small file tree in your home directory, archive it with `tar`, restore it to a separate path, and compare the files. Do not run disk-format commands on the boot device.
2. **Services and users:** create a disposable lab account through an approved administrator route. Give it only the rights needed for a named task. Start, inspect, and stop a lab service. Capture `systemctl status` and `journalctl -u` output. Remove the account and service override after recording evidence.
3. **Security:** set file ownership and permissions on a disposable directory. Test allowed and denied access from two lab identities. Check host firewall status before a rule change. Maintain console access and a rollback route.
4. **Automation:** write a shell script that checks a named service and records a timestamp. Run it twice against the same state, capture output and exit codes, and verify it does not duplicate or overwrite unrelated data.
5. **Troubleshooting:** inject a safe fault on a disposable service, such as an invalid path in a lab unit. Record the symptom, gather status and logs, repair the path, and demonstrate a successful restart. Restore the baseline snapshot when done.

Use the [storage performance worksheet](/linux-plus/linux-system-management/#compare-storage-latency-and-throughput-13) and [XFS recovery report](/linux-plus/linux-system-management/#interpret-an-xfs-recovery-report-13) before working with storage tools. Both use supplied records. Keep your worksheet decisions separate from tests you run in the VM.

In the [hard-link restore lab](/linux-plus/linux-system-management/#preserve-hard-links-during-a-restore-16), compare file contents and inode identity. Record which restore preserves both names as links to the same file.

In the [file creation exercise](/linux-plus/linux-security/#verify-permissions-on-new-and-existing-files-33), compare a file created under the old mask with new files and directories. Check the effective mode before treating a path as shared.

In the [Python interpreter exercise](/linux-plus/scripting-containers-automation/#verify-the-target-python-interpreter-43), distinguish a script that needs a newer runtime from a successful run that reports a hold.

In the [media sanitization exercise](/linux-plus/linux-security/#decide-whether-to-accept-a-media-sanitization-record-36), decide whether a device retirement record proves the approved outcome for the specific drive and its retained snapshot.

Compare [local listeners and remote service records](/linux-plus/linux-system-management/#compare-local-listeners-and-remote-service-records-14), then explain a [changed address mapping](/linux-plus/linux-troubleshooting/#explain-a-changed-address-mapping-53) using lease and switch records.

Use the [security audit case](/linux-plus/linux-security/#reconcile-three-security-audit-reports) to decide whether a patched package is running and whether a management listener respects the approved network boundary.

Review [NetworkManager objective 1.4 terminology](/linux-plus/linux-system-management/#identify-the-networkmanager-selector-and-profile) before comparing a saved profile with an active connection. [Match the connection editor to the installed release](/linux-plus/linux-system-management/#check-networkmanager-package-ownership) when recording package ownership.

[Interpret `nmconnect` for exam study](/linux-plus/linux-system-management/#interpret-nmconnect-for-exam-study) and choose the documented command for a connection activation question.

[Identify the installed NetworkManager selector](/linux-plus/linux-system-management/#identify-the-installed-networkmanager-selector) using the Debian package and launch records.

## Check Your Work

A reviewer should be able to follow your lab log without guessing the host, command order, or expected result. For each domain, include the initial state, task, command or UI path, observed output, one failure and its cause, verification, and rollback. Redact credentials and personal data. A successful command with no read-back does not show the final state.

Use the [Linux+ practice test](/linux-plus-practice-test/) to find recall gaps. Then check each numbered official objective against a lab result or a deliberate study note. The practice test and five lessons are study aids. They do not replace the official blueprint or hands-on assessment.

## Resources

- [Final XK0-006 V8 objectives, version 5.0 PDF](https://lecbyo.files.cmp.optimizely.com/download/90b9ac985c0e11f0b004a2a93c999a21)
- [Historical XK0-006 draft objectives, version 3.0](https://lecbyo.files.cmp.optimizely.com/download/4ae79a48529711f08baa4a1390fb0d85)
- [CompTIA exam study tips](/articles/tips-and-tricks-for-passing-comptia-exams/)
- [XK0-006 objective review](/linux-plus-xk0-006-practice-test/)
- [Linux+ practice test](/linux-plus-practice-test/)
- [Courses and Playbooks](/courses-and-playbooks/)

## Practice Test Scope

The linked XK0-006 practice bank currently contains 61 questions. Treat it as recall practice, not proof that you covered every V8 objective. The five lessons are structured around the current domains, and the official objective PDF remains the topic checklist. Record a lab result or study note for each objective you mark complete.

The [XK0-006 objective review](/linux-plus-xk0-006-practice-test/) includes 30 scenarios across the 29 numbered objectives. The extra scenario asks you to identify the documented NetworkManager selector behind the likely study meaning of `nmconnect`. Use the feedback to choose a lesson or lab check. The 61-question link above opens the general recall bank.

## Final XK0-006 objective crosswalk

CompTIA's [Linux+ V8 page](https://www.comptia.org/en-us/certifications/linux/) lists exam details and domain weights. Use the final version 5.0 PDF above for numbered objectives and examples. The earlier Version 3.0 draft link provides historical context.

| Domain | Numbered objectives | Lesson |
|---|---|---|
| 1. System Management | 1.1–1.7 | [Linux System Management](/linux-plus/linux-system-management/) |
| 2. Services and User Management | 2.1–2.6 | [Services and User Management](/linux-plus/services-user-management/) |
| 3. Security | 3.1–3.6 | [Linux Security](/linux-plus/linux-security/) |
| 4. Automation, Orchestration, and Scripting | 4.1–4.5 | [Scripting, Containers, and Automation](/linux-plus/scripting-containers-automation/) |
| 5. Troubleshooting | 5.1–5.5 | [Linux Troubleshooting](/linux-plus/linux-troubleshooting/) |

For each numbered objective, compare its subordinate topics with the lesson. Record a study note or a result from a disposable lab, with the distribution, tool versions and observed outcome.
