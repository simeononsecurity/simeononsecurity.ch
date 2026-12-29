---
title: "How to Check Your Windows 11 Secure Boot 2023 Certificates"
date: 2026-12-29
lastmod: 2026-12-29
toc: true
draft: false
description: "Check Windows Security and Event Viewer to confirm your Windows 11 Secure Boot 2023 certificate update."
genre: ["Windows Security", "Endpoint Security"]
tags: ["Windows 11", "Secure Boot", "UEFI CA 2023", "Event 1808", "Event 1801"]
cover: "/img/cover/windows-11-secure-boot-2023-certificates.webp"
coverAlt: "A computer monitor showing a shield with a check mark."
coverCaption: "Check the certificate update status from Windows."
---

Windows 11 reports **Secure Boot is on**. Did your PC also finish installing the 2023 Secure Boot certificates? Open the **Secure Boot** card in Windows Security and read the complete status message. If the certificate status is unclear, check the System event log. Both checks are read-only.

<!--more-->

## Read the Full Windows Security Status

Use a supported Windows 11 release with current updates. Microsoft began rolling out certificate status details in the Windows Security app in April 2026. Use the [Microsoft status guide](https://support.microsoft.com/en-us/servicing/os/secure-boot/2026/03/secure-boot-certificate-update-status-in-the-windows-security-app) to match the message on your PC.

1. Open **Start**, search for **Windows Security**, and open the app.
2. Select **Device security**.
3. Open or locate **Secure Boot** and read the text beside the badge.

For a completed update, Microsoft shows this message:

> Secure Boot is on and all required certificate updates have been applied. No further certificate changes are needed.

Read the status message even if the badge is green. Microsoft warns a green checkmark alone does not confirm the certificate update.

If the message reports an older boot trust configuration, install applicable Windows updates and restart if prompted. If the message says Microsoft paused updates for a known issue, wait for the supported resolution.

If the message names a hardware or firmware limitation, record the exact wording and check your PC maker's support page. For a managed PC, give the information to your administrator.

| What the app shows | What to record |
|---|---|
| The complete message confirms all required updates | Fully updated. Save the check date. |
| Older certificate or update pending | Secure Boot status and the pending update message. Recheck after Windows Update completes. |
| Warning to take action, hardware limitation, or missing certificate details | Exact message or missing section. Continue with the event check and relevant support guidance. |

`msinfo32` reports whether Secure Boot is enabled on the PC. See the [Windows installation guide](/articles/how-to-install-windows-10-and-windows-11-from-scratch/#check-uefi-secure-boot-and-tpm) for the enablement check. Use the certificate status text or System event evidence to assess the certificate update.

## Check Event Viewer

1. Open **Event Viewer** from the **Start** menu.
2. Expand **Windows Logs** and select **System**.
3. Select **Filter Current Log**. Enter `1808,1801` in the event IDs box.
4. Sort by date and time. Open the relevant entries and read the **General** message to confirm each relates to Secure Boot certificates.

Compare the events in timestamp order. Microsoft's [Secure Boot deployment playbook](https://techcommunity.microsoft.com/blog/windows-itpro-blog/secure-boot-playbook-for-certificates-expiring-in-2026/4469235) gives these meanings:

| Event ID | Level | Meaning |
|---|---|---|
| `1808` | Informational | The required new Secure Boot certificates have been applied to the device firmware. |
| `1801` | Error | The updated Secure Boot certificates had yet to be applied to the firmware when Windows wrote the event. |

For example, an October `1801` followed by a November `1808` and the full success message in Windows Security describes a PC whose update completed. The old event is part of the rollout history. A relevant `1808` and the full success message are sufficient on their own.

If the latest relevant event is `1801` and Windows Security still shows an older certificate, record the check as pending. If the filter is empty or your account lacks access to the System log, use the app status and relevant support guidance.

## Respond to a Pending or Blocked Update

Keep the PC on a supported Windows release and install applicable Windows updates. When Windows or your manufacturer calls for a firmware update, use the device-specific instructions. Check your [BitLocker recovery key](/articles/windows-bitlocker-recovery-before-reinstall/#where-to-find-your-bitlocker-recovery-key) before firmware maintenance if drive encryption is active. The certificate check itself requires no firmware setting changes.

As of October 19, 2026, the original 2011 Windows bootloader signing certificate had expired. Microsoft explains in its [expiration and bootloader update guidance](https://support.microsoft.com/en-us/servicing/os/secure-boot/2026/10/kb5132953-windows-production-ca-2011-expiration-bootloader-updates) why existing PCs still start and why updated certificates matter for future bootloader updates. Avoid treating a successful startup as proof of the certificate update.

Record your Windows version, exact Secure Boot status, and timestamp of the most recent relevant event. If the device still shows a blocked update, use those details with [Microsoft's troubleshooting guidance](https://learn.microsoft.com/en-us/troubleshoot/windows-client/windows-security/update-secure-boot-certificates) or the manufacturer. Keep device identifiers and recovery keys out of a public troubleshooting post.
