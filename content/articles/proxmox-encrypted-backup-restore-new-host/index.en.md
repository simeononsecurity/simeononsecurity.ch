---
title: "Restore an Encrypted Proxmox Backup on a Replacement Host"
date: 2026-12-29
lastmod: 2026-12-29
toc: true
draft: false
description: "Use the original Proxmox backup key on a replacement host, restore an isolated VM, and verify a known file and service."
genre: ["Virtualization", "Backup and Recovery", "Home Lab"]
tags: ["Proxmox VE", "Proxmox Backup Server", "Encrypted Backups", "Disaster Recovery", "VM Restore"]
cover: "/img/cover/proxmox-encrypted-backup-restore-new-host.webp"
coverAlt: "A separate key and storage vault point toward a replacement server."
coverCaption: "The replacement host needs the backup and its authorized recovery key."
---

Your replacement Proxmox VE host reaches Proxmox Backup Server, but the original host is gone. How do you restore the **encrypted VM backup**? Register the datastore with the **original key**, restore to an unused VM ID, and keep the guest off the production network. Then verify a known file and service from the guest console.

<!--more-->

## Key Takeaways

- Recover the **original key** from storage separate from the failed host.
- Confirm the **PBS server identity** and select the intended backup before restoring.
- Boot a restored guest **without production access** and test the workload.

## Prepare the Replacement Host

This example restores one QEMU VM from an encrypted **Proxmox Backup Server (PBS)** snapshot. Use a supported Proxmox VE host with access to the PBS datastore or an authorized copy. Have PBS credentials with read access to the correct datastore and namespace, an independently verified TLS certificate fingerprint for a server with a self-signed certificate, and a local target with enough free space.

Retrieve the separately stored encryption key matching the snapshot. Proxmox VE’s [PBS storage documentation](https://pve.proxmox.com/pve-docs/chapter-pvesm.html#storage_pbs) describes the storage key file, its `--encryption-key` import option, and the requirement for a key without password-based derivation for this storage backend. If the snapshot uses a different key or your recovery records specify a separate master-key recovery procedure, follow the documented recovery process for that backup before using this example.

Estimate roughly 15 minutes of operator work for a prepared lab. Transfer, disk writes, and guest boot add time based on the backup size and host. Keep a known checksum and service test from the backup date in your recovery record. For coverage and recovery-time planning, use the [Proxmox VM backup restore drill](/articles/proxmox-vm-backup-restore-drill/).

{{< figure src="encrypted-restore-path.webp" alt="The PBS datastore and separately saved original key both feed a replacement host, which restores an isolated VM." caption="Example recovery path. The replacement host needs both the encrypted snapshot and its original key." >}}

## Add the Datastore With the Original Key

Use these commands on the **replacement PVE host**. Replace the server, datastore, username, key path, and fingerprint with values from your records. The example uses the datastore’s root namespace. If your backup is in a namespace, select it in the storage configuration before listing backups.

Keep the staged key in a root-only directory. Confirm the self-signed server fingerprint from its trusted management console or recovery record. Enter the PBS password at the prompt. Leave keys and credentials out of terminal captures and support tickets.

~~~bash
pvesm add pbs pbs-recovery \
  --server pbs.example.net \
  --datastore lab-backups \
  --username restore@pbs \
  --fingerprint 'REPLACE_WITH_VERIFIED_TLS_FINGERPRINT' \
  --encryption-key /root/recovery/pbs-original.enc \
  --password

pvesm list pbs-recovery
~~~

Find the encrypted snapshot using the expected **source VM ID and backup timestamp**. Copy the full value in the **Volid** column. For example, `pbs-recovery:backup/vm/101/2026-12-28T02:00:00Z` identifies a snapshot of source VM `101`. Use the value from your own listing. This listing checks which backups your account sees. A successful restore verifies key usability. If the list is empty, check the datastore, namespace and access rights first.

## Restore to a New VM ID

Pick an unused destination VM ID and confirm your target storage ID. In this example, `920` is the new ID and `local-lvm` is the disk target. Substitute the exact volume ID from the previous command in place of `REPLACE_WITH_BACKUP_VOLUME_ID`.

~~~bash
qmrestore 'REPLACE_WITH_BACKUP_VOLUME_ID' 920 \
  --storage local-lvm --unique 1 --start 0 --live-restore 0

qm config 920
~~~

The [qmrestore manual](https://pve.proxmox.com/pve-docs/qmrestore.1.html) documents the disk target, unique Ethernet address and startup options. `--start 0` keeps the guest stopped after the restore. `--live-restore 0` disables immediate startup while the restore runs. Review the completed task and inspect the restored devices before boot.

Disable start-at-boot and **disconnect all guest network adapters**. Attach an adapter only if a test needs network access and you have a lab bridge with no production uplink. Check passed-through devices and shared storage mounts before use.

## Prove the Guest Works

Boot from the replacement host’s management console. In this example, a Linux guest contains `/srv/app/recovery-sample.txt` and serves a local health endpoint on port `8080`. Use the baseline from the backup date. Change the test path and endpoint to match your workload.

~~~bash
sha256sum /srv/app/recovery-sample.txt
curl -fsS --max-time 5 http://127.0.0.1:8080/health
~~~

Expect the **recorded file hash** and the application’s expected health response. For example, the recovery record would show VM `920`, guest boot confirmed, checksum matched, local health endpoint returned `ok`, and network isolation retained. These are expected results for the example. Test external dependencies separately from isolated guest recovery.

## Troubleshoot the Recovery

| Symptom | Next check |
|---|---|
| TLS verification error | Compare the certificate fingerprint with the trusted PBS record. Stop if the values differ. |
| No matching backup appears | Check datastore, namespace, role and snapshot timestamp. |
| Key or decryption error | Compare the backup’s key identity with the original separately stored key. A newly generated key does not decrypt the snapshot. |
| Guest starts and the health check fails | Inspect service logs and dependencies from the isolated console. Preserve the restored data and the failure evidence. |

## Next Steps

Record which copy you restored, which target you used, and whether the file and service checks passed. Keep the original key accessible through your authorized recovery process. Retain the isolated VM for follow-up under your recovery policy.
