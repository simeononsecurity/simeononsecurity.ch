---
title: "How to Move Signal to a New Phone and Keep Your Message History"
date: 2026-12-29
lastmod: 2026-12-29
toc: true
draft: true
description: "Move Signal to a new phone. Choose the right backup, protect older attachments, and verify your chats before a reset."
genre: ["Privacy", "Messaging"]
tags: ["Signal", "phone migration", "message backup"]
cover: "/img/cover/signal-transfer-message-history-new-phone.webp"
coverAlt: "Illustration of two phones with conversation bubbles and a lock between them."
coverCaption: ""
---

Your trade-in is tomorrow. Your Android phone has a trip conversation with an old photo, a recent image, and a PDF you still need. You have the new iPhone beside you. **How do you move Signal without losing those files?** Restore a compatible backup during setup and save anything your backup excludes while the old phone still opens it.

Follow this fictional move from the first check on Android to the decision to erase it. The worked example uses the **free Signal Secure Backups plan**. An offline simulation shows which records come back. Your own finish line is opening the items you need on the new phone or in a separate copy you control.

## Start with the chat on the old phone

Open the trip conversation on Android. Find a regular text message from yesterday, an image from 12 days ago, a PDF from 30 days ago, and the trip photo from 60 days ago. Open the full files now. Record their dates and filenames somewhere private. A thumbnail or the presence of a conversation says little about whether the full attachment is retrievable.

Keep the **same registered number** reachable for an SMS or call while you set up the destination. If a number change is part of the move, follow Signal’s separate number-change procedure while the old account is active and before creating the backup you intend to restore under the new number. Check which number Signal shows before you retire the old device. [Signal’s registration requirements](https://support.signal.org/hc/en-us/articles/360007318691-Register-a-phone-number) · [Change your phone number in Signal](https://support.signal.org/hc/en-us/articles/360007062012-Change-Number)

## Choose the route before registering

The trip chat still opens, but Android and iPhone use different platforms. That makes **Signal Secure Backups** the route the current support guide documents for this move. The result changes if the old device is missing or the only copy lives in a backup folder.

| What you still have | Route to check |
| --- | --- |
| **Old phone with chats, same platform** | Use direct transfer between nearby phones or restore a compatible backup. |
| **Old phone with chats, different platform** | Enable Signal Secure Backups on the old phone, wait for a completed backup, and restore on the new one. |
| **An existing Secure Backup and its key** | Restore during setup using the same number. Choose the option for an unavailable old phone when needed. |
| **A local phone backup and its credentials** | Check its format against the target platform. A legacy Android backup protected by a 30-digit passphrase requires Android. |
| **Only Signal Desktop shows the chats** | Check Signal Desktop’s backup feature and preserve the complete folder and its key. A supported Desktop restore brings over the stored history and replaces any phone history. |
| **No usable history or backup** | Register with an empty chat history. iCloud or iTunes device backups and a Signal PIN do not restore Signal conversations. |

**If all you have is an Android backup folder, keep it intact.** Signal’s backup release notes describe a newer on-device folder format shared across platforms, while its support comparison still excludes Android-to-iPhone local restore. If your updated destination offers a restore for your folder, verify its contents before relying on it. If the Android phone is still usable, create a Secure Backup for the documented cross-platform route. [Signal’s backup and transfer comparison](https://support.signal.org/hc/en-us/articles/10074659364122-Backups-and-Device-Transfers-on-Signal) · [Signal’s backup format release notes](https://signal.org/blog/backup-improvements/) · [Signal Desktop backup guide](https://support.signal.org/hc/en-us/articles/10870366816410-Signal-Desktop-Backups)

## Save the trip photo before you move

The **free media window is 45 days**. Eligible ordinary chat text has no 45-day cutoff. Signal treats individual messages larger than 128 KB as text attachments, so those follow the free media window too. View-once items and messages due to disappear within 24 hours are excluded. The 60-day trip photo in this case falls outside the free archive even though the conversation itself is eligible. [Signal Secure Backups coverage and exclusions](https://support.signal.org/hc/en-us/articles/9708267671322-Signal-Secure-Backups) · [Signal’s explanation of long messages](https://signal.org/blog/backup-improvements/)

On Android, open the chat, tap the contact or group name, open **Shared media**, and find the old photo. Open the attachment’s three-dot menu and tap **Save** to keep a copy outside Signal. Put the file somewhere you will still control after the trade-in, then open the saved copy there. It remains separate from the restored chat. When you need older media inside Signal, the paid plan covers up to 100 GB of media. Verify coverage and completion before trusting it. If you use Optimize Storage, turn it off and download media kept only in the backup before canceling the paid plan. Signal says offloaded media is permanently deleted when the subscription ends. [Save an attachment from Signal](https://support.signal.org/hc/en-us/articles/360007317471-View-and-save-media-or-files) · [Signal’s backup setup and restore guide](https://support.signal.org/hc/en-us/articles/360007059752-Backup-and-Restore-Messages)

Now open **Settings → Backups** on the Android phone. Set up Signal Secure Backups, save the **64-character recovery key** in a private place you will be able to access from the new device, and wait for a completed backup. The PIN for your account serves a different purpose. A legacy on-device passphrase or a key for another backup will not open this archive. [What the Signal PIN recovers](https://support.signal.org/hc/en-us/articles/360007059792-Signal-PIN)

## Restore while the iPhone is in setup

1. **Start on the new phone.** Open Signal and choose **Restore or Transfer Account**. With the Android phone available, select the option indicating you have the old phone.
2. **Use Signal’s camera on Android.** Scan the QR code displayed by the iPhone from inside Signal on the Android phone. On the iPhone, choose **Restore Signal Secure Backup**. If the old phone is unavailable and you already have the archive, choose the corresponding unavailable-phone option to reach restore.
3. **Use the number and key from the backup.** Register the same number you backed up. Enter the matching 64-character recovery key when prompted, then wait for the restore to finish on a stable connection.
4. **Stop if the backup is missing.** Check the number, exact key, source backup completion, and connection. Preserve the old phone and the archive. If you passed the restore screen, Signal’s troubleshooting guide describes reinstalling on the destination to return to setup. First account for any messages already received there. Backup merging is unsupported, and enabling backups again after skipping restore risks replacing the archive with the new history. [Troubleshoot Signal Secure Backups](https://support.signal.org/hc/en-us/articles/10075139325850-Troubleshooting-Signal-Secure-Backups)

**If your move is within the same platform**, direct transfer uses a QR code from the new phone, scanned from inside Signal on the old one. On Android, keep Wi-Fi on, allow location as prompted, and verify the same 7-digit code on both screens. On iPhone, enable Wi-Fi, Bluetooth, and Signal’s local-network access, and turn off Low Power Mode. A completed iPhone direct transfer removes Signal data from the old phone, so make a compatible fallback backup first if you need one. If you chose local restore instead, copy the complete folder and keep its matching key. For an iPhone local restore, place the folder under **On My iPhone** in Files. If restoring from Desktop, keep the backup folder name unchanged and keep the Desktop copy until the phone is verified. [Signal’s direct transfer and on-device restore steps](https://support.signal.org/hc/en-us/articles/360007059752-Backup-and-Restore-Messages)

## Open the trip chat on the iPhone

Seeing the conversation is the first check. Open the image and PDF, verify their contents, and find the text from yesterday. Then look for the old photo separately. The following **offline simulation** applies the free backup rules to the six example records. It compares retained sample payloads byte for byte and uses no live app or registered account.

| Record when the backup runs | Simulated restore result |
| --- | --- |
| **Ordinary chat text, 1 day old** | Retained. Sample bytes matched. |
| **Recent image, 12 days old** | Retained. Sample bytes matched. |
| **Trip PDF, 30 days old** | Retained. Sample bytes matched. |
| **Old trip photo, 60 days old** | Excluded by the free media window. |
| **View-once item, 1 day old** | Excluded by the view-once rule. |
| **Disappearing message, 12 hours left** | Excluded by the expiry rule. |

The old photo’s absence from the restored chat matches the free plan. If the 12-day image or 30-day PDF is missing, check the last successful backup, your source inventory, and whether the file opens on Android. A recent missing file deserves investigation before you give up your source. For a test with real phones, use two reserved test accounts, record the app versions and backup time, and compare the files you opened before and after the restore. Send a message from the iPhone, verify the reply, and repeat the history check in a group chat.

## Decide when the Android phone is ready to retire

In the worked case, the text and recent files return in the model. The saved copy covers the older photo. The move is ready only when your **required files open**, your test message reaches the other account and the reply comes back, and the separate copies remain accessible without the old phone. Check Signal’s linked devices and unlink devices you no longer control. If a computer holds your only copy of a conversation, preserve it before relinking or resetting it. [Manage linked devices in Signal](https://support.signal.org/hc/en-us/articles/360007320551-Linked-Devices)

Keep the backup credentials with the backup you verified. Then you have a clear answer if a file is missing at trade-in: it belongs in the restored chat, in the separate copy you saved, or on the old phone you still need to keep.

[Compare Signal with other secure messaging apps](/articles/session-vs-status-vs-signal-vs-threema-secure-messaging-comparison/).
