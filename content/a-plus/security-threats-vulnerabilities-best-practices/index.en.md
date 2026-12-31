---
title: "CompTIA A+ (220-1202): Security"
date: 2025-01-01
lastmod: 2026-12-31
weight: 7
toc: true
draft: false
description: "Study CompTIA A+ 220-1202 security. Check antivirus and firewall status, verify a Windows restore point, and review wireless security and hardening."
genre: ["CompTIA A+ Course", "Security", "Malware", "Wireless Security", "Windows Security", "IT Support", "CompTIA Certification", "Help Desk", "Social Engineering", "Cybersecurity"]
tags: ["CompTIA A+", "220-1202", "security", "physical security", "MFA", "BitLocker", "NTFS permissions", "WPA3", "malware", "ransomware", "phishing", "social engineering", "hardening", "data destruction"]
cover: "/img/cover/comptia-a-plus-security-physical-logical-wireless-malware.webp"
coverAlt: "An illustration showing various security elements including a badge reader, biometric scanner, firewall, and malware icons set against a dark background with vibrant colors."
coverCaption: "Master Security for the A+ 220-1202 Exam"
---

[Click Here to Return To the CompTIA A+ Course Page](/a-plus-start/)

**Security** is **28%** of the **CompTIA A+ 220-1202 Core 2** exam, tied for the largest Core 2 domain. This module covers physical and logical security, Windows settings, wireless protocols, malware, social engineering, hardening, and data destruction. *Security knowledge protects every system you support, so master these controls.*

Security is everyone's job, and the technician is the first line of defense. You lock down access, configure permissions, recognize attacks, and remove malware. This module builds the practical security skills the exam demands.

## Physical and Logical Security

You combine physical barriers with logical access controls.

| Physical | Logical |
|----------|---------|
| Bollards, fences, mantraps | Access Control Lists (ACLs) |
| Badge readers, key fobs | Least privilege |
| Biometrics (fingerprint, face) | Zero Trust |
| Locks, cameras, lighting | Multifactor authentication (MFA) |

**MFA** combines factors: something you **know** (password), something you **have** (token), and something you **are** (biometric). **Least privilege** gives each user only the access the job requires.

### Follow a contractor's access (2.1)

A contractor enters with a **smart card** or a **mobile digital key** on an enrolled phone. Door locks control entry. Equipment locks deter removal. Video surveillance records activity and an alarm alerts staff to events such as a forced door.

| Control | Role during a support visit |
|---|---|
| **Identity and access management (IAM)** | Ties the account and approved roles to the contractor |
| **Single sign-on (SSO)** | Reuses an authenticated session across eligible services |
| **Security Assertion Markup Language (SAML)** | Carries identity assertions from an identity provider to a relying service |
| **Privileged access management (PAM)** | Grants and records approved administrative access for a short window |
| **Data loss prevention (DLP)** | Applies rules to sensitive transfers such as copying a report to removable media |

*At the end of the visit, verify physical and logical access expire separately.* Check for active account sessions even after the contractor returns the badge.

**At the perimeter**, bollards block vehicle access, fences mark and restrict entry, and lighting improves visibility. A mechanical key operates a matching lock. A lost electronic key fob needs prompt revocation in the access system. Record which doors the credential covered.

**At sign-in**, a directory service stores and organizes users and groups. An access control list (ACL) assigns rights to identities. Under Zero Trust, a connection from inside the office still needs an access decision. Check identity, device state and the requested resource. Just-in-time access limits a grant to an approved task window.

**Factor check.** A hardware token provides evidence of possession. Depending on the service, an authenticator app generates codes or requests approval. Email, text and voice calls deliver messages through separate services. Two codes delivered to the same phone number both rely on control of the number. Follow the approved sign-in policy.

## Windows Security Settings

You harden Windows with built-in controls.

- **Microsoft Defender Antivirus** blocks known and behavior-based malware.
- **Windows Defender Firewall** filters network traffic.
- **NTFS vs share permissions**: NTFS applies locally and over the network, share permissions apply only over the network. *The most restrictive of the two wins.*
- **BitLocker** encrypts the whole drive, while **EFS** encrypts individual files.
- **User Account Control (UAC)** prompts before privileged actions.

### Check effective access (2.2)

A user opens a network folder with **Read** share permission and **Modify** NTFS permission. With no other grants or denies, the user reads files over the share but lacks write access through the share. At the local path, the share restriction does not apply. Check inherited group permissions separately from file attributes such as Hidden.

For daily work, use a **standard account**. Leave Guest disabled and treat Power Users as a legacy group. **Run as administrator** requests elevation for a task. Check the publisher and purpose before approving a UAC prompt. Windows Hello supports device-bound sign-in with a PIN or compatible biometric sensor.

**Practice check.** A new employee needs a personal directory and team documents. Assign the approved **home folder** for personal storage and a **security group** for team access. Folder redirection changes where a known folder such as Documents points. A logon script runs assigned tasks at sign-in. Test file access as the employee without elevating privileges.

**Compare sign-in methods.** A username identifies an account and a password verifies knowledge of a secret. Windows Hello supports passwordless sign-in with a device-bound credential. A PIN or biometric gesture authorizes its use. Single sign-on concerns access to additional services after authentication.

**Choose the encryption scope.** BitLocker encrypts a supported volume at rest. BitLocker To Go covers supported removable drives. EFS protects selected files on NTFS. Confirm the recovery key or certificate backup under policy before transferring a device to another user.

**Protection check.** For stale Defender definitions, request the approved security intelligence update and verify the new version and timestamp. Confirm antivirus and the active firewall profile report protection enabled. A managed exception needs an owner and an end time. After authorized maintenance, verify protection resumes and retest the approved application.

**Check the active provider (2.2).** A Windows 11 PC shows Defender Antivirus inactive. In Windows Security, open **Settings** and **Manage providers**. If an approved alternative handles antivirus protection, verify its health and update status. Check the firewall provider and active profile separately. Escalate missing required protection before handoff. [Windows Security app settings](https://support.microsoft.com/en-us/windows/security/windows-security/windows-security-app-settings) and [Microsoft Defender compatibility](https://learn.microsoft.com/en-us/defender-endpoint/microsoft-defender-antivirus-compatibility)

### Verify protection on the connected network (2.2)

A technician returns a Windows 11 laptop after maintenance. The baseline requires the assigned real-time antivirus provider and an enabled firewall for the active network. Decide whether each handoff passes.

| Laptop | Antivirus evidence | Firewall evidence | Expected handoff |
|---|---|---|---|
| A | Defender is off. No approved replacement provider appears. | Public is active and the Public firewall is on. | Hold for missing antivirus protection. |
| B | An approved provider is active, with real-time scanning on and current security intelligence. | Public is active and off. Private is on. | Hold for the disabled active firewall profile. |
| C | Defender is the assigned provider. Real-time protection is on and its security intelligence is current. | Public is active and the Public firewall is on. | Pass these two checks. |

On an authorized unmanaged practice PC assigned to use Defender, open **Virus & threat protection** and **Manage settings**. If real-time protection is off, turn protection on and check the resulting state. In **Firewall & network protection**, select the active profile and confirm **Microsoft Defender Firewall** is on. Enable the profile firewall if the approved practice configuration requires Windows Firewall and shows it off. If policy controls either setting, record the provider, profile and observed state and send the ticket to the control owner. Repeat the checks after the authorized correction. [Defender protection settings](https://support.microsoft.com/en-us/windows/virus-and-threat-protection-in-the-windows-security-app-1362f4cd-d71a-b52a-0b66-c2820032b65e) · [Windows Firewall profiles](https://support.microsoft.com/en-us/windows/firewall-and-network-protection-in-the-windows-security-app-ec0844f7-aebd-0583-67fe-601ecf5d774f)

## Wireless Security Protocols

You pick the strongest protocol the hardware supports.

| Protocol | Strength |
|----------|----------|
| **WEP** | Broken, never use |
| **WPA2** | AES encryption, still common |
| **WPA3** | Preferred current option where clients and access points support the selected mode |

Prefer a supported WPA3 mode with strong credentials and current device updates. WPA2 with AES-based CCMP remains a compatibility choice. Enterprise Wi-Fi commonly uses 802.1X with RADIUS. TACACS+ typically serves device administration. Kerberos issues tickets in domain environments, but is not a direct substitute for Wi-Fi authentication.

## Types of Malware

You identify malware by its behavior.

| Malware | Behavior |
|---------|----------|
| **Virus** | Attaches to files, spreads when run |
| **Trojan** | Hides in a useful-looking program |
| **Ransomware** | Encrypts data and demands payment |
| **Rootkit** | Hides deep in the OS to evade detection |
| **Keylogger** | Records keystrokes to steal credentials |
| **Cryptominer** | Steals CPU/GPU cycles to mine coins |
| **Fileless** | Runs in memory, leaves little on disk |

### Match the alert to the control (2.4)

| Alert | Interpretation |
|---|---|
| **Spyware** | Software gathers information about the user or device without proper authorization |
| **Adware** | Software displays advertising. Unexpected ads alone leave the source uncertain |
| **Boot sector virus** | Malware affects boot records. Escalate for trusted offline recovery |
| **Suspicious attachment** | An email security gateway filters messages before delivery. Report any copy reaching the inbox |

*For a protection warning, verify antivirus status, definition age and firewall state in the approved security console.* Record the result before choosing recovery or reinstallation.

## Social Engineering and Threats

You recognize attacks that target people and systems.

- **Phishing** uses fake emails to steal credentials, **vishing** uses voice calls, and **smishing** uses text messages.
- **Tailgating** follows an authorized person through a secure door.
- **Shoulder surfing** reads credentials over a shoulder.
- **DoS/DDoS** floods a service to take it offline.
- **SQL injection** and **XSS** attack vulnerable web applications.

Strong, unique passwords blunt many of these attacks. Read [how to create strong passwords](/articles/how-to-create-strong-passwords/).

### Classify a report (2.5)

A supplier appears to request a bank change through a familiar email thread. Treat the request as possible **business email compromise (BEC)**. Pause the transfer and verify through a known contact. **Spoofing** misrepresents an identity. A genuine mailbox under unauthorized control also presents a risk.

**Spear phishing** targets a specific recipient. **Whaling** targets a senior decision-maker. A QR code changes how a link reaches the reader. Include the reporting channel and independent verification step in antiphishing training.

A **supply chain** incident involves a trusted dependency or delivery pipeline. A **zero-day** threat involves a newly exploited flaw without an available fix at the time of exploitation. Record the affected product, version and vendor guidance. An unpatched system has a different remedy from an end-of-life system without ongoing fixes.

### Sort the reports before escalation (2.5)

| Report | Distinction to record |
|---|---|
| **Service unavailable** | Denial of service disrupts availability. Distributed denial of service involves multiple sources. An outage alone establishes neither cause. |
| **Unexpected Wi-Fi or certificate warning** | An evil twin imitates a trusted access point. An on-path threat involves an intermediary observing or changing traffic. Stop sensitive work and report the warning. |
| **Repeated sign-in failures** | Brute force describes repeated guesses across possible values. A dictionary attack draws guesses from a word list. Failed sign-ins alone leave the method uncertain. |
| **Unusual access by a staff account** | Insiders with legitimate access pose risks through deliberate misuse or mistakes. Check the authorized task and preserve the record before attributing intent. |
| **Web application alert** | SQL injection affects how a database interprets a query. Cross-site scripting (XSS) involves untrusted script running in a user's browser. Preserve the application alert and refer the report to the security team. |

*Compare the device with its approved baseline.* A noncompliant device falls short of a policy requirement. A current OS with a disabled firewall still lacks a required protection. Bring your own device (BYOD) means staff use personal devices for work. Check enrollment and controls separately.

## Malware Removal and Hardening

**Exam scope (2.6).** Use the seven groups below as a memory aid only. The official objective separates ten actions and limits the System Restore steps to Windows Home. Read the recovery safeguards before attempting any changes.

You follow the **CompTIA seven-step malware removal process**:

1. Investigate and verify the malware symptoms.
2. Quarantine the infected system.
3. Disable System Restore (Windows).
4. Remediate: update anti-malware and scan in safe mode.
5. Schedule scans and run updates.
6. Enable System Restore and create a restore point.
7. Educate the end user.

You **harden workstations** with data-at-rest encryption, strong password policies, account management, and by disabling unused services and AutoRun.

### Plan a safe recovery (2.6–2.8)

**Check the response plan first.** The ten actions listed later in this lesson describe the Windows Home study scenario. Disabling System Restore risks losing existing restore points. Preserve required evidence and confirm an authorized recovery path before changing recovery settings. An approved recovery console or preinstallation environment supports offline work when the installed OS is unreliable.

**Create a recovery point (2.6).** After approved remediation and verification on a Windows Home practice PC, search Start for **Create a restore point**. On the **System Protection** tab, select the Windows drive. If protection is off, choose **Configure**, turn on system protection, set the approved disk limit and select **Apply**. Choose **Create**, enter a description and select **Create** again. Record the result. A restore point protects system settings. Keep a separate backup of personal files. [Microsoft System Protection guide](https://support.microsoft.com/en-us/windows/experience/backup-recovery/system-protection)

**Verify a new restore point.** On a clean Windows Home practice PC or VM, use the controls above to create a point labeled `A+ recovery verification`. Record the system drive's protection status and the creation result. Open **System Restore** from **System Protection**, advance to the restore point list, and look for the matching description and current timestamp. Select **Show more restore points** if the option appears and the point is missing. Exit the wizard with **Cancel** after inspection. [Microsoft System Restore guide](https://support.microsoft.com/en-us/windows/experience/backup-recovery/system-restore)

**Review a failed handoff.** The ticket shows System Protection on for the Windows drive. The restore point list shows only a point from before remediation. Keep the recovery action open. Check the creation result, confirm the selected drive's settings and available disk space, and retry after correcting the reported cause. Close this check when the new point appears with its description and timestamp. Record restoration and malware clearance separately.

Before returning a workstation, verify **scheduled scans**, definition updates and the firewall profile. Disable unused guest access, enforce the assigned screen timeout and log-in schedule, and lock the laptop when unattended. Keep passwords and personally identifiable information out of tickets.

For a **personal phone** enrolled at work, distinguish the work profile from the owner's data. Check policy for screen lock, failed sign-in limits, app and OS patches, content filtering and remote backup. Verify which data the backup includes. *For a lost device, confirm ownership, authorization and wipe scope before any destructive action.*

### Prepare a shared workstation and phone (2.7–2.8)

**Shared workstation.** Replace default administrator credentials through the approved account process. Use a unique password of the required length. Check character types against complexity rules and follow the expiration policy. A password manager keeps separate credentials for each service. A BIOS or UEFI setup password restricts firmware changes independently of the OS account.

**End of shift.** Test whether the screen saver or idle timeout requires authentication on return. Sign out before another person takes over. Secure the laptop in a locked cabinet. Disable AutoRun under policy to limit automatic actions from media and disable unneeded services after checking dependencies.

**Managed phone.** Mobile device management (MDM) distributes configuration profiles and reports compliance. Check device encryption, required PIN strength and whether the profile permits face or fingerprint authentication. Verify OS and app updates separately. Review the failed sign-in limit and its lockout or wipe action in the profile. Avoid testing the limit on a working phone.

**Endpoint protection.** Check which antivirus or anti-malware functions the mobile platform permits. Review the agent's last report and confirm the content filter applies to the managed profile. If the device stops reporting, verify enrollment and connectivity before declaring the phone protected.

## Data Destruction

You destroy data so it cannot be recovered.

| Method | Type |
|--------|------|
| **Drilling, shredding** | Physical destruction |
| **Degaussing** | Magnetic wipe of HDDs |
| **Secure erase / cryptographic erase** | Software wipe |
| **Certified recycling** | Documented disposal |

*Get a certificate of destruction when a third party handles regulated data.*

**Check disposal evidence (2.9).** A standard format or a vendor tool labeled “low-level format” does not establish successful sanitization. Match the approved method to the media, record verification and distinguish a recycling receipt from a certificate of destruction. For an SSD, drilling a single hole risks leaving intact flash chips.

## Additional Security Objective Details

### Browser security and privacy (objective 2.11)

Use the browser's security and privacy settings to reduce exposure while preserving the functions a user needs. For a new browser profile or a reported redirect, pop-up, or credential prompt:

1. Confirm the browser came from its official vendor or approved software catalog. Check the publisher and update channel before signing in.
2. Install browser and operating-system security updates. Remove unknown or unnecessary extensions, and review each remaining extension's publisher, permissions, and update history.
3. Use a reputable password manager for unique credentials. Do not copy passwords into untrusted extensions or browser prompts.
4. Inspect the certificate and hostname before entering credentials or payment details. A valid certificate protects the connection to the named host. It does not prove that the site itself is trustworthy.
5. Clear relevant cookies and cached data when troubleshooting stale sessions or shared-device exposure. Private browsing limits some local history and session retention, but does not hide traffic from network operators or websites.
6. Review sync settings before enabling them on a shared or managed device. Confirm which passwords, history, payment details, and open tabs sync, and secure the account with MFA.
7. Check proxy and secure DNS settings when diagnosing unexpected routing or name-resolution behavior. Use the organization's approved proxy and DNS policy, and record the original setting before changing it.

Before installing a browser or extension, compare its publisher and package digest with a value from the vendor's trusted distribution channel when the vendor supplies one. A matching hash proves the file matches the published digest, not that the vendor or package is safe. Distinguish pop-up blocking from ad blocking. Review the site-specific exception before allowing a blocked pop-up, and remove temporary exceptions when the task ends.

Treat browser protections as layers. A certificate check, private window, proxy, or secure DNS setting does not replace endpoint updates, account security, or checking the destination. Compare these tasks with objective 2.11 in the [official 220-1202 objectives](https://comptiacdn.azureedge.net/webcontent/docs/default-source/exam-objectives/comptia-a-220-1202-exam-objectives.pdf).

Use the [version 4.0 CompTIA A+ Core 2 objectives PDF](https://lecbyo.files.cmp.optimizely.com/download/cefedfb2b8a511ef809306d06d323538) for the current 220-1202 objective 2.11 checklist.

Identity and access topics include directory services, IAM, MDM, DLP, SAML, single sign-on, just-in-time access, and privileged access management. Treat these as related controls with different jobs: authentication establishes identity, authorization grants specific permissions, and auditing records activity.

Recognize current examples beyond the common attacks above: QR-code phishing, spear phishing, whaling, business email compromise, spoofing, on-path attacks, brute-force and dictionary attacks, insider threats, supply-chain attacks, evil twins, and zero-day exploitation. Common weaknesses include unpatched or end-of-life systems, noncompliant configurations, missing endpoint protection, and unmanaged BYOD devices.

During SOHO malware response, first verify symptoms and isolate the affected system. Preserve needed evidence and user data under organizational policy. Use a trusted recovery environment when possible, remediate or reimage, update protections, verify the system, restore only known-good data, and explain safer user practices. Apply password length, uniqueness, and manager use alongside account restrictions, screen locks, firmware passwords, and data-at-rest encryption.

## Windows and Mobile Security Objective Details

For Windows scenario questions, distinguish a local account from a Microsoft account, standard from administrator rights, and NTFS permissions from share permissions. Check inheritance and the effective permission before changing access. Know how to apply Defender definitions, firewall application or port rules, Windows Hello sign-in, BitLocker or BitLocker To Go, EFS, UAC, and Active Directory tasks such as domain join, Group Policy, security groups, home folders, scripts, and folder redirection.

For workstation hardening, consider password length, character types, uniqueness, complexity, and the organization's expiration policy. Add firmware passwords where required, screen locks, logoff, restricted account permissions and times, approved password managers, device protection, and secure handling of PII and credentials. Mobile controls include screen locking, encryption, current software, vetted app sources, MDM policy, and remote wipe for managed devices.

For a wired or wireless SOHO network, change default administrator credentials, use current encryption such as WPA3 or WPA2 with AES when compatibility requires it, update router firmware, disable unused services and remote administration, and separate guest devices when the router supports it. Confirm the settings from a client after applying them.

## Secure the SOHO edge and wireless visibility (objective 2.10)

Disable Universal Plug and Play (UPnP) when applications do not need automatic mappings. UPnP can let a local device request inbound router mappings. If a hosted service requires inbound access, document the exact destination, protocol, port, owner, exposure, and removal date instead of opening broad ranges. A screened subnet (DMZ) places public-facing services behind a separate network boundary. A guest network isolates visitor devices from trusted clients when the router enforces that separation.

SSID hiding is not access control. Clients and access points still reveal network information during normal operation, and a hidden name does not replace strong encryption and authentication. Choose a visible or hidden SSID for operational reasons only, then protect access with supported WPA2/WPA3 settings, unique credentials, updates, and segmentation.

### Review a router handoff (2.10)

Place the **router** where visitors lack physical access to reset buttons and cables. Use an approved management path. An **IP filter** applies rules to network addresses. A **content filter** applies policy to categories or destinations. Neither verifies the identity of a visitor.

Review **port forwarding** entries against current service owners. Flag unused mappings for approved removal and keep unsolicited inbound traffic blocked by default. From a guest device, check internet access and verify the guest lacks access to a designated private test share.

**Practice check.** A router replacement leaves staff and guest devices on similarly named networks. Assign distinct network names (SSIDs), reconnect each test client to its intended network and verify guest isolation again. Use an encrypted management session from the approved administrative network. Disable unused physical switch ports where supported and close unnecessary firewall openings separately.

## Distinguish authentication codes and endpoint services (objectives 2.1 and 2.4)

An OTP is a password intended for one use. TOTP derives a code from a shared secret and time step. A standalone authenticator app generates codes locally. SMS delivers a code through the phone network and carries risks such as number reassignment, SIM swap, and message interception. Prefer phishing-resistant methods where supported and follow the account's recovery policy.

Stalkerware monitors a person's activity without appropriate consent. Potentially unwanted programs (PUPs) bundle intrusive or unwanted behavior but do not always meet a malware definition. EDR monitors and responds on endpoints. MDR is a managed service that supplies people and processes for detection and response. XDR correlates signals across multiple security layers. Product scope varies, so verify what data and response actions the service includes.

### Ten actions in the SOHO malware removal objective

The existing seven-step teaching sequence groups several actions. The 220-1202 objective lists these ten actions separately: investigate and verify symptoms; quarantine the system; disable System Restore in Windows Home; remediate the infection; update anti-malware software; scan and remove with an appropriate method such as Safe Mode or a preinstallation environment; reimage or reinstall when needed; schedule scans and updates; re-enable System Restore and create a point in Windows Home; educate the user.

### Data destruction choices

Choose a method for the media and sanitization goal. Wiping or cryptographic erase can address supported storage when the process verifies completion and key handling. Degaussing applies to magnetic media and does not sanitize most solid-state drives. Physical methods include shredding, drilling, crushing, or pulverizing according to the approved standard. Track custody and obtain disposal evidence when required.

**Check the disposal claim (2.9).** A recycler marks a hybrid drive destroyed after degaussing. Hold the disposition open. Degaussing leaves flash storage untreated and fails to establish destruction. Ask for evidence of an approved method covering every storage component and the required sanitization outcome. [NIST media sanitization guide](https://nvlpubs.nist.gov/nistpubs/SpecialPublications/NIST.SP.800-88r2.pdf)

Ordinary formatting changes filesystem structures and does not establish that prior data is unrecoverable. For disposal or reuse, select a sanitization method approved for the exact media, verify completion, and retain the required record. Do not treat a successful format command as proof of secure erasure.

## Read a wireless compatibility setting (objective 2.3)

An access point lists **WPA2 with TKIP or AES**. Temporal Key Integrity Protocol (TKIP) is a legacy protection option. The WPA2 label alone leaves the negotiated cipher unclear. Check the client connection details for AES-based CCMP.

If one printer still requires TKIP, check for a supported firmware update or a wired connection before replacing the printer. Keep TKIP disabled on the shared network. Verify a test print and confirm the remaining wireless clients use the approved security mode.

### Follow a paper record from entry to disposal (2.1, 2.5 and 2.9)

A walk-through magnetometer detects metal objects. Staff still need to verify a visitor’s identity and purpose. If a visitor claims to be the new records courier, confirm the assignment through a known contact before releasing files. This check addresses impersonation.

Discarded documents create a dumpster diving risk. Use locked collection bins and record each transfer. For retired hard drives, incineration requires an authorized facility and a process approved for the media and local environmental rules. Reconcile drive serial numbers against the destruction certificate.

## Transfer a managed device between teams (objectives 2.1, 2.2, 2.7 and 2.8)

- **Entry.** An access control vestibule regulates passage between doors. Motion sensors detect movement and guards investigate exceptions. A retina scanner reads patterns inside the eye, a palm print scanner checks hand surface features and voice recognition compares vocal characteristics. Follow the approved fallback when a reader fails.
- **Directory.** Moving a computer object between Active Directory organizational units (OUs) changes which linked policies apply if scope and filtering differ. Record the original OU and verify effective policy after the move. Check group memberships separately.
- **Account.** Failed sign-in attempts trigger lockout according to policy. Account expiration ends access at a planned date even without a failed attempt. Check both before resetting a password.
- **Mobile device.** A pattern requires a secret gesture. A simple swipe offers no identity check. Confirm the approved device locator is enrolled before handoff. If the device goes missing, follow the organization’s privacy and reporting rules before requesting its location.

## Verify the Access Decision and Device State (2.1, 2.2, 2.7 and 2.8)

A badge reader checks a presented credential. A mobile digital key or smart card also needs an issuance, expiry and recovery policy. An alarm system reports a forced door or an unexpected open state. A guard checks the visitor's identity and purpose. Compare the events from both sources before attributing an entry. Biometric readers might use fingerprints, palm prints, facial features, retina patterns or voice. Check how enrollment and recovery handle a failed match.

| Check | Evidence to collect |
|---|---|
| Windows security posture | Review whether Defender Antivirus and the active firewall profile are on and whether security intelligence is current. Confirm approved exceptions apply only to the required app or port. An unexpected inactive state needs escalation to the control owner. |
| Local user or organization login | A local account exists on one computer. A Microsoft account identifies an individual using supported services. A managed directory identity follows organization policy. Check the allowed user role, local administrator membership and the default guest account's status. A legacy Power Users group supplies no reliable substitute for explicitly assigned permissions. |
| Sign-in and permissions | Windows Hello uses supported device-bound methods such as a PIN, face or fingerprint. Review the recovery method separately. A file attribute such as hidden affects display. An access permission controls what the principal may do. Evaluate share and NTFS permissions in the intended access path. |
| Domain onboarding | Verify the domain join, approved organizational unit, security group membership, sign-in script, home folder and any folder redirection. Confirm applied Group Policy with the intended user and device. An assigned policy alone provides incomplete evidence of the final result. |
| Workstation and mobile handoff | Test the screen-lock timeout and verify guest restrictions, temporary account expiry and failed sign-in policy. For a managed mobile device, verify profile, patch status, locator and backup scope. A personal-device profile has different ownership and wipe authority from a corporate profile. |

For browser support, distinguish browser cache from cookies and browsing history. Clearing cache refreshes saved site assets. Removing cookies might end the active session. Turning off an unneeded extension or plug-in narrows what runs in the browser. Review extension permissions, synchronization and the source of each installer. Use a digest only with a trusted reference from the publisher.

**Browser check (2.11).** A payroll report opens in a separate window. A pop-up blocker controls new windows, while an ad blocker filters advertising content or requests. Confirm the approved site and test a narrowly scoped exception under policy. If the browser requests an unfamiliar plug-in from a download mirror, stop and verify the requirement with the application owner.

## Verify drive protection before issuing the loaner (2.2) {#verify-loaner-drive-protection}

The managed Windows 11 Pro notebook in the [loaner-laptop capstone](/a-plus-start/#loaner-laptop-support-capstone) has an earlier approved firmware maintenance record. The current report names the correct operating system volume and shows `Fully Encrypted` and `Protection Off`. The ticket still marks protection as temporarily suspended.

**Decision.** Hold the handoff and refer the device to the authorized endpoint owner to resume the approved protection. Suspension and encryption status describe different properties. An encrypted volume with suspended protection is outside the release requirement. Request a fresh status report showing protection on for the correct volume. Verify that the approved recovery record belongs to the loaner and keep the recovery secret out of the ticket. [Microsoft BitLocker status guide](https://learn.microsoft.com/windows/security/operating-system-security/data-protection/bitlocker/operations-guide#check-the-bitlocker-status)

## Next Steps

Continue Core 2 with [Software Troubleshooting](/a-plus/software-troubleshooting-windows-apps-malware/) for malware diagnosis, and [Operational Procedures](/a-plus/operational-procedures-documentation-communication/) for policy. Review [Operating Systems](/a-plus/operating-systems-windows-linux-macos/) for Windows security tools. Return to the [CompTIA A+ Course](/a-plus-start/).
