---
title: "CompTIA A+ (220-1202): Operating Systems"
date: 2025-01-01
lastmod: 2026-12-31
weight: 6
toc: true
draft: false
description: "Master operating systems for the CompTIA A+ 220-1202 Core 2 exam. Learn OS types, installations, Windows editions, tools, command line, settings, networking, macOS, and Linux."
genre: ["CompTIA A+ Course", "Operating Systems", "Windows Administration", "Linux", "macOS", "IT Support", "CompTIA Certification", "Help Desk", "Command Line", "IT Fundamentals"]
tags: ["CompTIA A+", "220-1202", "operating systems", "Windows", "Linux", "macOS", "Chrome OS", "NTFS", "command line", "ipconfig", "Task Manager", "Registry Editor", "GPT", "MBR", "installations"]
cover: "/img/cover/comptia-a-plus-operating-systems-workspace.webp"
coverAlt: "An illustration of a modern workspace featuring three computer screens. One screen shows Windows with Task Manager, another displays macOS with its dock, and the third shows a Linux terminal."
coverCaption: "Master Operating Systems for the A+ 220-1202 Exam"
---

[Click Here to Return To the CompTIA A+ Course Page](/a-plus-start/)

**Operating Systems** is **28%** of the **CompTIA A+ 220-1202 Core 2** exam, the largest Core 2 domain. This module covers OS types, installations, Windows editions, tools, the command line, settings, and macOS and Linux. *Core 2 is software-focused, and this domain rewards hands-on practice in real systems.*

**Weight clarification:** Operating Systems is 28% of Core 2 and ties Security at 28%. Use the current objective table on the [A+ course hub](/a-plus-start/) for domain comparisons.

The operating system is where users and hardware meet. You install it, configure it, fix it, and secure it. This module covers the three desktop platforms and the Windows tools and commands you will use every shift.

## OS Types and Filesystems

You match the OS and filesystem to the device.

| OS | Common filesystem |
|----|-------------------|
| **Windows** | NTFS, ReFS, FAT32, exFAT |
| **macOS** | APFS, HFS+ |
| **Linux** | ext4, XFS, Btrfs |
| **Chrome OS** | Cloud-centric, ext4 underneath |
| **Mobile (Android/iOS)** | Sandboxed app storage |

**NTFS** supports permissions, encryption, and large files. **FAT32** is universal but caps files at 4 GB. **exFAT** removes that cap for large external drives.

**Check compatibility and file size separately.** Verify read and write support on both devices. A single file exactly **4 GiB** in size exceeds the FAT32 limit even on an empty drive.

**Choose a platform by its workload.** For a workstation, check whether the required desktop application supports Windows, macOS or Linux. A browser-based application on Chrome OS still needs a plan for offline work. For a phone or tablet, check the mobile release separately. An iPhone runs iOS, an iPad runs iPadOS and an Android device needs a compatible Android package.

**Check the storage role.** ReFS adds corruption detection for supported Windows storage workloads. APFS supports snapshots on a Mac. For Linux, ext4 suits general desktop storage, while XFS handles large files and concurrent writes well. Before sharing an external disk, verify both systems support reading and writing the selected format.

## Installations and Upgrades

You deploy Windows the right way for the situation.

| Method | Use |
|--------|-----|
| **Clean install** | Fresh OS, wipes the disk |
| **In-place upgrade** | Keeps apps and files |
| **Image deployment** | Mass rollout from one image |
| **Repair install** | Fixes a broken OS, keeps data |

**Separate partitioning from formatting.** A partition table identifies regions of the disk. Formatting creates a filesystem on a selected volume. If a replacement PC needs a remote network installation, confirm the deployment service assigns the right image to the device and check the target volume before accepting any changes.

**Partition styles** matter at install: **GPT** supports drives larger than 2 TB and many partitions, while **MBR** is the legacy limit of four primary partitions and 2 TB.

### Pick a recovery source (1.1–1.2)

A workstation has a failed internal drive. Which **boot source** still works? A recovery partition on the failed drive is unavailable. Check for an approved USB flash drive, external boot disk or network installation service. An internet recovery option depends on firmware support and connectivity. A hot-swappable connection alone says nothing about boot support.

**Before upgrading**, check vendor support dates for the target release. An end-of-life (EOL) release without security updates needs a migration plan. Verify backups of files and user preferences, application compatibility and availability of third-party storage and network drivers. Test a restore before formatting any target.

**Practice check.** A design team needs to exchange a single 6 GB file between Windows and macOS. FAT32 tops out at one byte below 4 GiB per file. For removable media, choose **exFAT** if both computers and organization policy support the format. *Use approved encrypted storage for restricted material.*

## Windows Editions

You pick the edition by required features.

| Edition | Key features |
|---------|--------------|
| **Home** | Basic, no domain join |
| **Pro** | Domain join, BitLocker, Group Policy, RDP host |
| **Enterprise** | Volume licensing, advanced management |

*Only Pro and higher can join a domain and host Remote Desktop.*

**Check the installed edition.** Windows 10 typically shows tiles in Start. Windows 11 uses pinned apps and a centered taskbar by default. Users change layouts, so confirm the edition under System before planning an upgrade. Home supports outbound Remote Desktop connections. For a workstation hosting sessions or requiring full BitLocker drive management, check for Pro or a suitable higher edition. Some Home devices offer automatic device encryption.

### Check upgrade eligibility (1.3 and 1.10)

For **Windows 11**, check for a supported 64-bit processor, a Trusted Platform Module (TPM) version 2.0 and UEFI firmware with Secure Boot capability alongside memory, storage, graphics and display requirements. A supported edition and enough RAM alone leave hardware eligibility unresolved.

A **32-bit application** sometimes runs on a 64-bit OS through a compatibility layer. Verify the application's dependencies and any required hardware token driver separately. A 64-bit-only application needs a compatible 64-bit environment. Pilot the installation on a representative device and verify licensing before scheduling a fleet rollout.

## Windows Tools

You manage the system with built-in utilities.

- **Task Manager** shows processes, performance, startup apps, and services.
- **Event Viewer** logs system, application, and security events.
- **Disk Management** creates, formats, and resizes partitions.
- **Registry Editor (regedit)** edits the Windows configuration database. *Back up the registry before edits.*
- **MMC snap-ins** host tools like Device Manager and Local Users and Groups.

### Trace a missed backup (1.4)

A backup should start at noon. Check the trigger and last result in **Task Scheduler** (**`taskschd.msc`**). Compare the time with **Event Viewer** (**`eventvwr.msc`**). If the task ran slowly, use **Performance Monitor** (**`perfmon.msc`**) to compare disk and processor counters over the same interval on the next approved run.

In **Task Manager**, check Services for a stopped dependency and Processes for a busy application. Performance shows overall resource use. Startup lists programs configured to launch at sign-in. A startup entry alone provides no evidence of a scheduled noon run.

| Support question | Console to check |
|---|---|
| **Does Windows detect the backup device?** | Device Manager (**`devmgmt.msc`**) shows hardware status. Disk Management (**`diskmgmt.msc`**) shows disks and volumes. Leave unexpected initialization prompts alone. |
| **Which account holds the certificate?** | Certificate Manager (**`certmgr.msc`**) shows the current user's store. A service running under another identity needs a separate check. |
| **Who belongs to the local backup group?** | Local Users and Groups (**`lusrmgr.msc`**) lists local memberships on supported editions. |
| **Where does a local restriction originate?** | Local Group Policy Editor (**`gpedit.msc`**) shows local rules on supported editions. Compare applied policy before attributing the restriction to a local rule. |

*Verify the next backup by restoring a test file under the intended account.*

## Command-Line Tools

You troubleshoot fast from the command line.

**Choose one diagnostic for the question.** The block mixes inspection, repair and file copying. Confirm approval and a tested backup before repairs or writes. The final example copies subdirectories and preserves destination-only files. See the copy and mirror comparison below.

```powershell
ipconfig /all          # View full IP configuration
ping 8.8.8.8           # Test connectivity
nslookup example.com   # Query DNS
netstat -ano           # List connections and owning PIDs
sfc /scannow           # Repair protected system files
chkdsk /f              # Check and fix the filesystem
robocopy C:\src D:\dst /E   # Mirror folders, including subdirs
```

For a deeper reference, read the [Windows command line guide](/guides/windows-command-line-guide/) and the [Windows directory structure guide](/articles/windows-directory-structure-guide/).

### Find a missing file (1.5–1.6)

In **Command Prompt**, use **`cd`** without arguments to display the current drive and directory. Use **`dir`** to list visible entries and **`dir /?`** for help. If the file appears in another folder, correct the working directory before treating the file as missing.

In **File Explorer**, show file name extensions to distinguish a document from a shortcut with the same base name. Show hidden items when the support task requires them. Visibility and access permissions are independent. *Leave unexpected attachments closed.*

**Command safety.** The **`format`** command creates a filesystem on the specified volume and risks data loss. For a missing folder, check the drive letter and directory first. A format prompt on a previously readable drive warrants a recovery assessment.

## Windows Settings and Networking

You configure how Windows joins and protects the network.

- **Workgroup vs domain**: a workgroup is peer-to-peer, a domain is centrally managed by Active Directory.
- **Windows Defender Firewall** filters inbound and outbound traffic.
- **VPN connections** tunnel traffic securely to a remote network.
- **Proxy settings** route web traffic through a filtering server.

### Read the support ticket (1.4, 1.6 and 1.7)

| Request | First check |
|---|---|
| **Slow shared computer** | Task Manager's Users view shows resource consumption by signed-in session |
| **Missing printer** | Compare Devices and Printers with the assigned print queue |
| **Missing mail profile** | For classic Outlook, check the Mail control panel when available |
| **Search misses local files** | Check Indexing Options for the affected folder |
| **Legacy site connection** | Check Internet Options for applications using those system settings |
| **Battery drains with lid closed** | Compare the active power plan's lid action on battery and external power |
| **Unexpected startup behavior** | Fast startup saves kernel state across supported shutdowns. Compare a full restart |

A commuter switches from **wired Ethernet** at work to a **wireless wide area network (WWAN)** through cellular service. The browser works, but a mapped drive fails. Check the metered connection policy and required VPN before changing firewall settings.

**Practice check.** After the approved VPN connects, the user opens the authorized network path directly. The drive letter still fails. Inspect the mapping and signed-in account. *Keep the public network profile and avoid broad firewall exceptions.*

### Set up a loaner PC (1.6–1.7)

| Request | Where to check |
|---|---|
| **Adjust the workspace** | Use System for display settings, Sound for the output device and Personalization for the background. Check Gaming for capture options. For larger text, check Ease of Access or Accessibility. |
| **Correct dates and input** | Use Time and Language for the time zone and keyboard layout. Check Privacy for microphone access and Devices for paired hardware. |
| **Review user access** | Check Accounts for sign-in options and User Accounts for account type. Use Apps to review installed software. |
| **Review maintenance** | Check Update and Security on Windows 10 or Windows Update on Windows 11 for update history. Administrative Tools, also called Windows Tools on newer releases, groups management utilities. |
| **Adjust folder behavior** | In File Explorer Options, General controls how folders open. View controls hidden files and whether Windows hides known file extensions. |
| **Diagnose an idle USB device** | USB selective suspend saves power by suspending individual idle devices. Compare behavior before and after idle time with the same power plan. |

*If a label differs, search Settings for the task and confirm the Windows version.*

Under **Network and Internet**, choose the approved Wi-Fi network or Ethernet adapter. Compare its address with the assigned configuration. Dynamic addressing uses DHCP to supply settings. A static assignment needs the approved address, subnet mask, gateway and DNS servers. The IPv4 address and mask identify the local subnet. The default gateway handles traffic without a more specific route. DNS resolves names.

**Practice check.** A loaner on hotel Wi-Fi needs a file share. Keep the public profile for an untrusted connection. Reserve the private profile for trusted networks under policy. A metered connection limits some background transfers. After connecting the approved VPN, enter the assigned network path in File Explorer. Verify access with the user's account before mapping a drive.

## macOS and Linux

You support the other two desktop platforms.

- **macOS** uses **System Settings**, **Terminal**, **FileVault** disk encryption, **Time Machine** backups, and **Spotlight** search.
- **Linux** runs core commands you must know:

**Interpret the examples before running anything.** APT's update operation refreshes package information. Installing updates requires a separate action. The DNF installation example lacks a package name. The permission example changes access, so use only a disposable exercise file.

```bash
ls -l            # List files with permissions
chmod 755 file   # Set permissions
sudo apt update  # Update packages (Debian/Ubuntu)
sudo dnf install # Install packages (Fedora/RHEL)
```

New to Linux? Start with the [best Linux distros for beginners](/articles/best-linux-distros-for-beginners/).

### Identify the scope of a fault (1.8–1.9)

On a Mac, **`/Applications`** commonly holds shared apps. **`/Library`** holds system-wide support files, while **`~/Library`** sits inside one user's home folder under **`/Users`**. A problem affecting one account warrants a check of user settings before reinstalling shared software. Leave **`/System`** to macOS.

Check the **App Store** or approved software catalog for the app's origin. For removal, follow the developer's uninstall procedure, especially for packages with background services. Confirm approved backups before removing user data.

### Locate a missing Mac document (1.8)

**Finder** browses folders and mounted volumes. **Spotlight** searches indexed content. If the editor appears in the Dock but its window seems missing, open Mission Control to check the other desktops, called Spaces. A Dock shortcut launches an app even when no document window is open.

For a file in **iCloud Drive**, check the Apple Account (formerly Apple ID), sync status and corporate restrictions. **Continuity** links tasks across supported devices, such as handing off an open document. Use iMessage for messages and FaceTime for audio or video calls. **Keychain** stores credentials. A request to sign in again warrants an account check before changing saved credentials.

Use **System Settings** (formerly System Preferences) to check Displays for monitor arrangement, Network for connectivity and Printers & Scanners for device selection. Review Privacy permissions for file access and Accessibility settings for input or visual aids. Check Time Machine for an earlier backup if a file is missing.

**Disk Utility** shows attached storage and volumes. **Terminal** opens a command shell. **Force Quit** ends an unresponsive application at the risk of losing unsaved changes. Try a normal save and quit first.

**Maintenance check.** If policy requires an antivirus agent, verify its protection status and review the installed OS patch level. Rapid Security Responses delivered selected security fixes between regular updates on supported releases. Newer releases use the term Background Security Improvements. Check which mechanism the installed release supports.

### Choose a Linux tool (1.9)

| Question | Tool and purpose |
|---|---|
| **Where is the file?** | **`pwd`** shows the current directory. **`find`** locates entries by criteria such as name. **`grep`** selects lines matching a pattern. |
| **Read or edit?** | **`cat`** prints file contents. **`nano`** opens a text editor. |
| **Keep the original?** | **`cp`** copies, **`mv`** moves or renames and **`rm`** removes entries. Verify the destination before any removal. |
| **Who controls the file?** | **`chown`** changes ownership and **`chmod`** changes permissions. Check both before requesting changes. |
| **Which account runs a task?** | **`su`** switches user identity. **`sudo`** runs an authorized command as another user, often the privileged root account. |
| **Is storage available?** | **`mount`** attaches a filesystem to the directory tree. **`fsck`** invokes filesystem checks. Follow the filesystem's recovery procedure before any repair. |
| **Which process is busy?** | **`ps`** gives a snapshot. **`top`** refreshes process and resource information. |
| **Which network layer failed?** | **`ip`** shows addresses or routes. **`ping`** checks echo replies and **`traceroute`** reports responding hops. **`dig`** queries DNS. **`curl`** transfers data using a URL. |

*For a lab site with a working DNS lookup and a failed page load, check the service response separately. Name resolution alone proves little about application health.*

On Linux, **`df`** reports filesystem space and **`du`** estimates space used by selected files and directories. Use **`man`** for local documentation. For a full filesystem warning, identify the affected mount first and review usage only in authorized directories.

| Linux file | Diagnostic purpose |
|---|---|
| **`/etc/passwd`** | Local account names, home directories and shells |
| **`/etc/shadow`** | Restricted password and aging records. Keep contents out of tickets |
| **`/etc/hosts`** | Local name mappings |
| **`/etc/fstab`** | Persistent filesystem mount definitions |
| **`/etc/resolv.conf`** | Resolver configuration, often generated by a service |

*Trace startup in order.* A **bootloader** loads the kernel, the **kernel** manages hardware and memory, and an initialization system such as **systemd** starts services. A failed service after login calls for a different check from a missing boot menu.

## Additional Operating System Objective Details

Objective 1.10 asks you to match an application's CPU architecture, memory, graphics, storage, hardware-token, and operating-system requirements before installation. Compare physical media, ISO downloads, and image deployment, then check device, network, operational, and business impact.

Windows management also includes Certificate Manager, Local Users and Groups, Task Scheduler, Performance Monitor, Group Policy Editor, System Information, Resource Monitor, System Configuration, Disk Cleanup, and drive optimization. Practice locating settings for devices and printers, installed programs, sound, indexing, File Explorer, power, accessibility, time and language, updates, personalization, apps, privacy, gaming, accounts, and network connections. In Windows networking scenarios, distinguish a domain from a workgroup, set IP, DNS, subnet and gateway values, select public or private network profile, access a UNC path, and recognize metered-connection limits.

Use the Microsoft Management Console (MMC) to add and organize snap-ins such as Device Manager, Event Viewer, and Local Users and Groups. `gpupdate /force` requests a Group Policy refresh. `gpresult /r` reports applied policy for the current user or computer. For disk inspection, open `diskpart`, run `list disk`, `list volume`, and `exit`. Review the output before any change. Commands such as `clean`, `delete`, or `format` alter data and do not belong in a read-only inventory check.

For macOS, recognize application bundle and package handling, Applications, Users, Library, and System folders. Practice System Settings for displays, networks, printers, scanners, privacy, accessibility, and Time Machine. Other named features include Mission Control, multiple desktops, Keychain, Spotlight, iCloud, Finder, Dock, Continuity, Disk Utility, FileVault, Terminal, and Force Quit. Also review Apple ID and organization restrictions, supported updates and Rapid Security Response, backups, and antivirus choices. Corporate controls can change which settings and services a user can manage.

Linux objective tools include `pwd`, `mv`, `cp`, `rm`, `chown`, `grep`, `find`, `fsck`, `mount`, `su`, `curl`, `dig`, `traceroute`, `cat`, `top`, `ps`, `du`, `df`, and `nano`. Know the purpose of `/etc/passwd`, `/etc/shadow`, `/etc/hosts`, `/etc/fstab`, and `/etc/resolv.conf`, along with the kernel, systemd, bootloader, and root account. Commands and file locations can vary by distribution, so identify the distribution before choosing a package or service command.

For cloud productivity tools in objective 1.11, configure email, storage synchronization and folder selection, collaboration applications, identity synchronization, and license assignment. Confirm a user can sign in and access only the assigned services. The exam also expects lifecycle and compatibility checks across Windows, Linux, macOS, Chrome OS, and mobile operating systems, including filesystems such as ReFS, XFS, and exFAT.

### Copy and mirror behavior

The `robocopy` example with `/E` copies subdirectories, including empty ones, but does not remove destination-only files. `/MIR` mirrors by deleting destination items absent from the source, so confirm source and destination carefully and use a disposable test folder before relying on it.

### Interpret copy results before closing a ticket (1.5)

A support team is moving work files to a replacement PC. Its `robocopy /E` job must preserve destination-only files and folders. Review the **supplied logs** before accepting the transfer. [Microsoft Robocopy return codes](https://learn.microsoft.com/windows-server/administration/windows-commands/robocopy#exit-return-codes)

| Return code | Supplied log | Support decision |
|---:|---|---|
| **1** | Copied the requested files, with no extras or copy failures reported | Compare the files against the transfer list and open a sample under the user's account |
| **3** | Copied files and found a destination-only folder, with no copy failure | Check who owns the extra folder and preserve it under the migration policy |
| **8** | At least one file failed to copy | Leave the ticket open. Record the failed file and error, then check access or file state before retrying |

**Choose the safe next step.** An operator proposes mirroring the destination after code 3 to clear the extra folder. Keep the approved copy mode. A destination-only folder is allowed, and a mirror could remove data the migration must preserve. Any code **8 or higher** reports a copy failure. Keep the original files until the destination verification passes.

### Distinguish installation, power, and package behavior

A clean OS install installs a fresh system image to a selected target. It does not automatically wipe every disk or partition in the computer. Confirm the target and preserve required data before installation. Sleep preserves a low-power session in memory, while hibernate writes session state to storage and powers down further. Lid-close and USB selective-suspend behavior depend on configured policy and device support.

On macOS, a `.dmg` is a disk image often used to distribute software, a `.pkg` is an installer package, and `.app` is an application bundle. Opening a disk image does not by itself prove that an app is installed or trusted. Check the publisher and source before running an installer.

### Windows console aliases and exam weights

Recognize common MMC snap-in launch aliases, including `certmgr.msc`, `compmgmt.msc`, `devmgmt.msc`, `diskmgmt.msc`, `eventvwr.msc`, `gpedit.msc`, `lusrmgr.msc`, `perfmon.msc`, `services.msc`, `taskschd.msc`, and `wf.msc`. Availability differs by Windows edition. On Core 2, Operating Systems is 28%, tied with Security, rather than uniquely the largest domain.

## Plan a workstation deployment (objectives 1.2, 1.3 and 1.10)

A lab needs two operating systems on one workstation. **Multiboot** lets the user choose an installed system at startup. Verify backups and partition assignments first, then test each boot entry. For a fleet of identical lab PCs, **zero-touch deployment** automates setup from an assigned configuration. Test one device and verify its policies and applications before expanding the rollout.

For an existing Windows 10 x64 workstation with 3 TB of RAM, compare [Microsoft’s physical memory limits](https://learn.microsoft.com/en-us/windows/win32/memory/memory-limits-for-windows-releases). Pro supports up to 2 TB and **Pro for Workstations** supports up to 6 TB. The hardware must also support the installed capacity. **Windows N editions** omit certain media technologies. If playback fails on an N edition, check the application’s media dependencies and the applicable Media Feature Pack.

A design application requires 8 GB of dedicated video RAM (VRAM). A PC with 32 GB of system RAM and 4 GB of dedicated VRAM falls short by 4 GB of VRAM. Check the graphics adapter’s dedicated memory separately from shared system memory.

**Pilot decision (1.10).** An integrated graphics adapter often shares system memory. Check the vendor's dedicated graphics requirement before buying more RAM. Compare the CPU model, free storage and OS release with the application requirements. For an offline site, confirm approved physical media includes the required installer and dependencies.

**Rollout check.** A 2 GB package downloaded separately by 40 PCs transfers about 80 GB before retries. Schedule a pilot outside the billing run. Check disk use, network load and a sample invoice. If printing fails, halt deployment and restore the prior application under the rollback plan.

## Interpret Windows support evidence (objective 1.5)

Use `hostname` to identify the computer, `whoami` to confirm the account running the command, and `winver` to check the Windows version and build. If the support session uses a different account, repeat user-specific checks in the affected user’s session.

For an approved lab destination, `tracert` shows responding hops along the route. `pathping` samples the path over time to estimate loss. If one router answers only half its probes while the destination answers every probe, the router might limit replies to itself. Look for loss continuing through later hops before blaming the link.

### Match the support request to the platform (1.1, 1.5, 1.8 and 1.11)

- **Apple devices.** An iPad runs iPadOS. On a Mac, check the signed-in account and network connection for iMessage or FaceTime issues. For missing trackpad gestures, check the gesture settings and whether the input device supports the requested action.
- **Windows commands.** With no arguments, `net use` lists network resource connections and `net user` lists local user accounts on a workstation. A missing mapped drive calls for the first check. For directory management, `md` creates a directory and `rmdir` without the recursive option removes an empty directory.
- **Cloud productivity.** A team edits a budget in a spreadsheet, drafts a report in a word processor and presents slides during a video conference. Give an external reviewer view access to the presentation and verify the private budget stays restricted when someone shares a link by instant messaging.

**Practice check (1.11).** A new hire signs in but lacks a mailbox. Check whether identity synchronization created the intended cloud account, then verify the assigned license includes email and the mailbox has finished provisioning. Send a test message within the approved lab. Select one permitted folder for storage sync and verify a sample document appears on a second authorized device.

### Match a Windows symptom to a utility (objective 1.4)

Use `msinfo32.exe` (System Information) to identify the installed hardware and `resmon.exe` (Resource Monitor) to see which process is reading the disk now. For a startup issue, `msconfig.exe` (System Configuration) shows boot and service settings.

For a nearly full drive, review the file categories in `cleanmgr.exe` (Disk Cleanup). For a drive maintenance question, check the media type and optimization status in `dfrgui.exe` (Optimize Drives). A maintenance schedule alone tells you little about free space.

## Choose the Install Source and Scope (1.2 and 1.10)

A system with a supported firmware menu might start from an approved USB or external solid-state drive, a local recovery partition, a network deployment service or internet recovery. External drives still need firmware support and an approved boot image. If the internal disk fails, a recovery partition on the same disk fails with it. Select the destination by device model, capacity and partition layout before formatting.

An in-place repair installation of a supported Windows release aims to keep selected applications and files. A feature update moves the system to a different supported release. In either case, check installed drivers, licensed applications, storage and backup restoration before changing the production system. A managed image fits a batch of similar workstations. An approved downloadable package fits a smaller change. An ISO contains a disk image which you mount or write to supported media according to the deployment plan.

## Resolve More Windows Support Requests (1.4, 1.6 and 1.7)

| Request | What to check |
|---|---|
| Verify a configuration in the registry | Registry Editor (`regedit.exe`) displays a hierarchy of configuration values. Start with the scope, such as the active user or whole system. Export the specific approved configuration before a change and record the reason. |
| Diagnose a missing setting or control | Check the Settings category and the matching legacy Control Panel item where available. Programs and Features helps with installed desktop software. Network and Sharing Center describes adapter and network status. File Explorer options control extension display, hidden items and view behavior. Accessibility appears as Ease of Access on older releases. |
| Explain power behavior | A plan defines sleep, lid and external power behavior. Standby uses a supported low-power state. Hibernate saves the session to storage. Fast startup retains kernel state on supported shutdowns. Compare results with a full restart before declaring a startup issue fixed. |
| Resolve a missing shared resource | Check domain or workgroup membership, the signed-in identity, the file server name and the exact share path. Confirm IP address, subnet mask, gateway, DNS and proxy before changing the connection. Compare an assigned drive or printer with the direct approved path. If access needs a firewall exception, restrict it to the application, profile and traffic required. |

Use the system settings for the affected account when available. Check display, sound, language, privacy and accessibility separately. A setting changed for the support technician's account might leave the original user's session unchanged.

## Next Steps

Continue Core 2 with [Security](/a-plus/security-threats-vulnerabilities-best-practices/) and [Software Troubleshooting](/a-plus/software-troubleshooting-windows-apps-malware/). Close out the exam with [Operational Procedures](/a-plus/operational-procedures-documentation-communication/). Return to the [CompTIA A+ Course](/a-plus-start/) and review [tips for passing CompTIA exams](/articles/tips-and-tricks-for-passing-comptia-exams/).
