---
title: "CompTIA A+ (220-1202): Operational Procedures"
date: 2025-01-01
lastmod: 2026-12-31
weight: 9
toc: true
draft: false
description: "Master operational procedures for the CompTIA A+ 220-1202 Core 2 exam. Learn documentation, change management, backups, safety, environmental controls, communication, scripting, and AI basics."
genre: ["CompTIA A+ Course", "Operational Procedures", "Documentation", "Change Management", "Backups", "IT Support", "CompTIA Certification", "Help Desk", "Professionalism", "IT Fundamentals"]
tags: ["CompTIA A+", "220-1202", "operational procedures", "documentation", "change management", "backups", "3-2-1 rule", "ESD", "safety", "communication", "scripting", "remote access", "AI basics"]
cover: "/img/cover/comptia-a-plus-operational-procedures.webp"
coverAlt: "A futuristic IT workspace with multiple screens showing documentation and change management tools, alongside safety gear and backup devices, all set against a dark background."
coverCaption: "Master Operational Procedures for the A+ 220-1202 Exam"
---

[Click Here to Return To the CompTIA A+ Course Page](/a-plus-start/)

**Operational Procedures** is **21%** of the **CompTIA A+ 220-1202 Core 2** exam. This module covers documentation, change management, backups, safety, environment, professionalism, scripting, remote access, and AI basics. *This domain is about doing the job correctly and professionally, not just technically.*

A great technician follows process. You document your work, manage change safely, back up before you break things, stay safe, and treat customers well. This module covers the professional habits that keep IT running and keep you employed.

## Documentation Best Practices

You record everything so others can follow your work.

| Document | Purpose |
|----------|---------|
| **Ticketing system** | Tracks issues and resolutions |
| **Asset management / CMDB** | Inventories hardware and software |
| **Standard Operating Procedures (SOPs)** | Step-by-step process guides |
| **Knowledge base** | Reusable how-to articles |
| **Network topology diagrams** | Maps the network layout |

### Trace a printer ticket (4.1)

**Example ticket.** “Clinic reception reports the badge reader on the assigned printer stopped responding after a driver change. I classified this as a printing issue affecting one desk. Secure printing works in the next room.” Link the authorized requester and device records. Assign severity from the impact matrix and route unresolved driver issues to the endpoint team.

**Progress and resolution.** Record the test time, result and next owner. For example, “The previous driver restored the badge prompt. Reception verified release with a test page with no patient information.” Add the approved package version and installation options to the standard procedure. Submit reusable, sanitized troubleshooting steps for knowledge base review.

**Asset record.** An inventory lists devices. A configuration management database (CMDB) also links them to services and dependencies. Trace the asset tag from purchase through assignment, service and retirement. Verify warranty coverage before ordering a replacement and recover any transferable license when retiring the device.

## Change Management

You control change so it does not cause outages.

1. **Request** the change with a documented form.
2. **Assess risk** and the scope of impact.
3. **Test in a sandbox** before production.
4. **Get approval** from the change board.
5. **Plan a rollback** in case the change fails.
6. **Implement** during a maintenance window.
7. **Document** the result.

*A rollback plan is what saves you when a change goes wrong.*

### Classify a printer change (4.1–4.2)

A clinic requests a printer driver update. Record the **asset tag**, affected departments, symptoms and vendor support case. Link the custom package installation procedure to the ticket. Keep any confidential incident report in the restricted incident system.

| Change type | Example |
|---|---|
| **Standard** | A tested package installed under a current preapproved procedure |
| **Normal** | A new driver requiring risk review, approval and a scheduled pilot |
| **Emergency** | An outage requiring expedited authorization under the emergency process |

*Urgency changes the approval path.* Check for a change freeze and record the authorized exception where required.

**Practice check.** The new driver passes ordinary printing but releases confidential jobs without a badge. Reject the pilot, halt rollout and follow the approved rollback plan. Require a second user acceptance test for badge release before rescheduling.

**Complete the change request (4.2).** For a pilot, name the affected queue, driver version, technician and reviewer. Include the date, start and end times and time zone. A reviewer checks the package and test plan before approval. Rate the risk using likelihood and impact. Even a single printer poses a high confidentiality risk if private jobs print unattended.

**Separate backup from rollback.** Save the current queue settings and retain the approved prior driver. The rollback plan names who restores them, the failure condition and the latest safe start time. Verify badge release again after rollback and record the result.

## Backup and Recovery

You protect data with the right backup type and rule.

| Backup type | What it copies |
|-------------|----------------|
| **Full** | Everything, slowest |
| **Incremental** | Changes since the last backup |
| **Differential** | Changes since the last full |
| **Synthetic full** | A full rebuilt from prior backups |

The **3-2-1 rule** keeps **3** copies of data on **2** media types with **1** copy offsite. *Test restores regularly because an untested backup is not a backup.*

### Choose a restore chain (4.3)

A **Sunday full backup** precedes daily incremental backups on Monday, Tuesday and Wednesday. To recover Wednesday night, select Sunday and all three increments in order. With daily differentials instead, select Sunday and Wednesday's differential.

**Practice check.** Tuesday's incremental backup fails verification. Wednesday's incremental backup alone leaves a gap. Locate an intact copy from the offsite set or choose an earlier complete recovery point with the owner's approval. Restore a test file to an alternative location and verify content, permissions and timestamp against the expected version.

**Plan for a site outage.** An onsite copy speeds local recovery. An offsite copy protects against loss of the building. For a monthly restore test, select a different retained recovery point each month. Record whether the file opens under the correct account and how long recovery took.

**Choose a retained version (4.3).** A grandfather-father-son rotation keeps seven daily copies, four weekly copies and twelve month-end copies. A user needs the March 31 report. By June 15, every daily and weekly copy contains an April revision. Which copy should you test?

**Expected result.** Restore the March 31 month-end copy to a separate folder. Compare the report period and totals with the approved March figures. If either check fails, keep the current file intact and flag the mismatch to the owner. Monthly retention preserves the March version after the daily and weekly copies expire.

## Safety Procedures

You protect yourself and the equipment.

- **ESD straps and mats** prevent static damage to components.
- **Electrical safety** means unplugging before service and never opening a PSU or CRT.
- **Proper lifting** uses the legs, not the back.
- **Fire safety** uses a Class C extinguisher for electrical fires.

**Fire response (4.4).** Raise the alarm and follow the evacuation plan. The Class C designation above uses the US system for energized electrical equipment. Attempt firefighting only with training, authorization, a clear exit and the right extinguisher for the hazard.

**Move a heavy PC safely.** Clear the path first. Keep the load close, bend at the knees and turn with your feet. Ask for help or use a cart for an awkward load. If the grounding pin on the power cord is damaged, take the cord out of service and obtain an approved replacement.

## Environmental Controls

You handle materials and power responsibly.

- **MSDS/SDS** sheets describe safe handling and disposal of chemicals.
- **Battery and toner disposal** follows local regulations, never the trash.
- A **UPS** provides battery backup and clean power during outages.
- A **surge suppressor** protects against voltage spikes.
- Maintain proper **temperature and humidity** to prevent damage and static.

**Choose the cleanup method (4.5).** Dust near an intake calls for the manufacturer's approved cleaning method, such as an electronics-safe vacuum or controlled compressed air. A toner spill needs its own procedure. Avoid blowing loose toner into the room. Keep equipment away from blocked vents and sources of heat or moisture.

**Retire an asset.** Check retention holds and approved data sanitization before releasing a device to an authorized electronics recycler. Match the receipt to the asset ID and record the disposition.

## Policies, Privacy, and Professionalism

You follow legal and ethical rules.

- **Chain of custody** documents evidence handling for incidents.
- **DRM and EULA** govern software licensing and use.
- **Regulated data** like PII, PHI, and PCI requires special handling.
- **Acceptable Use Policies (AUPs)** define proper use of company systems.

You use **professional communication**: clear language, active listening, setting expectations, and respecting the customer. *Never argue or talk down to a user, even when they are wrong.*

### Handle a difficult visit (4.6–4.7)

A clinic calls about a failed printer with **patient records** in the output tray. Ask authorized staff to secure the pages before the visit. Keep healthcare information, payment card details and government-issued identifiers out of support notes. If someone viewed restricted material, follow the incident process and notify the designated manager. Leave external reporting decisions to authorized staff under applicable law and policy.

If you expect a delay, **contact the customer** with a revised arrival time. Follow the site's dress requirements and preferred professional titles. Put personal calls and messages aside. Ask an open-ended question such as *What happens after you present your badge?* Listen, then restate the symptom before recommending a repair.

**Example update.** “Your job appears in the queue, but the printer displays no release prompt. I’ll check the reader and call in 20 minutes. If the reader needs replacement, I’ll confirm which secure printer you should use.” Record the agreed option and follow up after the user's next print job.

**Privacy terminology (4.6).** PCI refers to the payment card industry. Cardholder data includes the primary account number. Apply the approved retention and handling rules to the data itself and keep card details out of the ticket.

### Check terms before a replacement (4.6)

**License evidence.** Match the purchase record, permitted use, device or user count and transfer rights to the proposed installation. The end-user license agreement (EULA) states terms. Digital rights management (DRM) enforces selected restrictions. Successful activation alone leaves entitlement unresolved.

**Compare agreements.** A perpetual license grants ongoing rights to a covered version under its terms. Check separate expiration dates for upgrades and support. Look for workplace exclusions in a personal-use license. Confirm corporate coverage before deployment. Open-source licenses also impose conditions, such as preserving notices when redistributing software.

**Confidentiality.** A one-way nondisclosure agreement (NDA) binds the receiving party. A mutual NDA covers both parties' disclosures. Check the permitted recipients and retention rules before giving a repair vendor access to records. If a legal hold conflicts with scheduled deletion, preserve the records and refer the conflict to the compliance owner. Leave any required law enforcement notification to the designated incident lead under applicable policy.

### Respond to an upset customer (4.7)

**Prepare for the visit.** Check whether the site expects formal or business casual dress and ask how the customer prefers to be addressed. Silence personal alerts and defer social media, personal calls and unrelated interruptions. Ask the user to close private documents before screen sharing and keep printed records out of view.

**Example response.** “You’ve already tried twice and still have a queue of patients waiting. Which printer worked last? I’ll check whether we have a secure alternative while we arrange repair.” Acknowledge the disruption, avoid blame and explain the next action in plain language. Share the service record only with authorized recipients.

## Scripting and Remote Access

You automate tasks and support users remotely.

| Extension | Language | Use |
|-----------|----------|-----|
| **.bat** | Batch | Legacy Windows scripts |
| **.ps1** | PowerShell | Windows automation |
| **.vbs** | VBScript | Older Windows automation |
| **.sh** | Shell | Linux/macOS automation |
| **.py** | Python | Cross-platform scripting |
| **.js** | JavaScript | Web and automation |

| Remote tool | Use |
|-------------|-----|
| **RDP** | Full Windows remote desktop |
| **VPN** | Secure tunnel to a network |
| **SSH** | Secure command-line access |
| **VNC** | Cross-platform screen sharing |
| **RMM** | Remote monitoring and management |

### Review an automation request (4.8–4.9)

A support team proposes **one script** to collect an inventory, remap a network drive, install an update, start a backup and restart each workstation. Separate observation from changes. Check the source, interpreter, permissions and target list. A runaway loop risks exhausting memory or crashing applications.

**Practice check.** A pilot workstation reports a failed backup and an unsaved document. Stop before the restart. Record the failed stage, resolve the backup problem and agree on a new maintenance time with the user.

**Application deployment.** For an automated install, verify the approved package, test on one device and compare settings before and after the run. An unreviewed download risks introducing malware. Limit retries and stop on repeated errors to avoid exhausting resources or crashing the browser or host.

| Remote task | Access decision |
|---|---|
| **Observe a dialog** | Share one application in an approved videoconference. Leave remote control off |
| **Transfer a log** | Use an approved file transfer service with restricted recipients and retention |
| **Manage a workstation** | Restrict Windows Remote Management (WinRM) or an RMM console to authorized administrators and log changes |
| **Support a virtual desktop** | Limit SPICE console access to the assigned guest and review clipboard sharing |

**Limit remote access.** A VPN supplies a network path. The destination still needs separate authorization. For RDP, restrict sign-in to the assigned desktop. For VNC, confirm protected transport and who sees the shared screen. For SSH, verify host identity before granting a command session. Record and end any temporary access.

*Close the session and verify access ends when the task finishes.*

### Verify the scope of a remote session (4.9)

A user approves **observation only** for a support call about an application error. The help desk chooses a one-window screen share. The following records come from a fictional test with a dummy file.

| Check | Result |
|---|---|
| **View the error** | The technician sees the approved application window |
| **Control the pointer** | The session rejects remote input |
| **Transfer the dummy file** | The transfer panel accepts the file |
| **Rejoin after the session ends** | The session rejects the old invitation |

**Should this session profile pass?** Hold it. The file transfer exceeds the approved scope even though pointer control and session reuse are blocked. Disable file transfer in the approved profile and repeat the same four checks. Accept the profile when the technician still sees the error and all three restricted actions fail. Record which settings and user consent apply to the session before using it with real data.

## AI Basics

The 220-1202 exam now includes basic AI concepts. You apply AI tools responsibly.

- **Application integration** brings AI into business workflows.
- **AI policy** covers appropriate use and plagiarism concerns.
- **AI limitations** include **bias**, **hallucinations**, and accuracy problems, so verify AI output.
- **Private vs public AI** differs in data security, data source, and privacy. *Never paste sensitive company data into a public AI tool.*

For the bigger picture, read [the state of AI in cybersecurity](/articles/state-of-ai-cybersecurity-2026/).

### Verify an AI ticket summary (4.10)

A ticket says a user **requested** a replacement. An AI summary says a manager **approved** the replacement. Compare the draft with the change record and correct the unsupported approval before anyone orders equipment. This invented detail illustrates a **hallucination**.

Check for **bias** by comparing the priority assigned to reports with equal impact but different wording. Apply the documented severity rules. Review source permissions, retention and sharing even for a private assistant. Credit borrowed material and follow the team's rules for disclosing AI assistance.

## Additional Operational Procedure Objective Details

For objective 4.1, keep tickets clear and searchable with user and device identifiers, issue category and severity, impact, escalation level, progress notes, and resolution. Asset records should track inventory, configuration, tags, procurement stage, warranty, license, and assigned user. Protect records with appropriate access and retention controls.

For change and recovery work, record purpose, owner, affected systems, risk, approval, schedule or freeze window, peer review, user acceptance, backup, rollback, and post-change results. Test backup restoration at a defined interval. A grandfather-father-son rotation keeps daily, weekly, and monthly restore points, while synthetic full backups consolidate prior backup data into a new full recovery point.

Classify a proposed change as standard, normal, or emergency under the organization's change process. Record its request, purpose, scope, risk, owner, approval, schedule, affected systems, testing, peer review, user acceptance, backup, rollback, and outcome. For customer communication, use suitable language and attire, listen without interruption, clarify the issue, set a timeline, share status, protect customer material, and follow up. Scripting examples include `.bat`, `.ps1`, `.vbs`, `.sh`, `.js`, and `.py`; check the interpreter and source before execution because a script can introduce malware, alter settings, or consume resources.

Remote access choices include RDP, VPN, VNC, SSH, remote monitoring and management tools, and screen-sharing applications. Verify the user's identity, obtain authorization, use an approved encrypted path, limit privileges, and end the session when support finishes. For scripts, identify the interpreter and file type before execution, and review the source and permissions.

## Additional Safety, Privacy, and Remote Access Details

Ground equipment as required and handle components in an ESD-safe way. Store parts in antistatic bags. Manage cables to prevent trips and strain, disconnect power before repair, and use goggles or a filter mask when the job requires them. Follow applicable government and workplace safety rules. Use compressed air or a vacuum only in a way approved for the device and work area.

Environmental care includes ventilation, equipment placement, dust control, and safe disposal of batteries, toner, and retired devices. Check the safety data sheet for materials that require special handling. Use a UPS for short power interruptions and conditioning, and a surge suppressor for transient overvoltage. These devices do not replace each other.

Protect incident evidence with a documented collection and custody process. Know the difference between personal and corporate software licenses, perpetual and subscription terms, and open-source license obligations. NDAs and mutual NDAs govern confidential information. Regulated data handling includes retention limits. A login splash screen communicates approved-use terms before access.

The remote access list also includes **WinRM** for Windows management and **SPICE** for virtualized desktop access. Third-party screen sharing, conferencing, file transfer, and desktop-management tools need approval and security controls. Verify identity and authorization, limit the session to its support purpose, use protected transport, and document the work.

## Separate service agreements, recovery paths, and incident evidence (4.1, 4.3, 4.5, and 4.6)

An internal SLA defines service expectations between groups in one organization. A vendor SLA defines obligations between the customer and provider. Compare service scope, measurement method, response target, exclusions, escalation, and remedy.

For a failed restore, recover to an alternate location first when the recovery plan supports it. Verify the copy and application before overwriting the original. An in-place overwrite reduces rollback options and needs explicit approval.

A brownout is a partial or degraded loss of power. A blackout is a complete loss. Follow electrical safety procedures, protect equipment, and record the time and affected systems before recovery.

During evidence collection, capture volatile state before it disappears when safe and authorized. Preserve an original and a verified working copy, record hashes and custody, and escalate when evidence handling exceeds your role. Do not copy sensitive data to an unapproved location.

### Add onboarding and offboarding to operational procedures

For onboarding, verify approved identity, role, device, software, group membership, training, and access owner before provisioning. For role changes, remove permissions no longer needed and approve new access separately. For offboarding, coordinate account and session revocation, device return, data transfer, credential and token rotation where needed, license recovery, and record retention. Track completion without placing credentials in the ticket.

## Choose a Safe Work Area and Explain the Service (4.4 to 4.7)

For an internal PC repair, follow the vendor's power isolation instructions before handling components. An ESD strap and mat protect sensitive electronics from static discharge. They do not protect you from hazardous voltage. Keep replacement parts in their protective packaging, route cables away from walkways and use the site's required eye and respiratory protection when dust or loose material makes them necessary.

If a battery is damaged or a toner cartridge leaks, stop and check the handling and disposal procedure for that material. Review the safety data sheet where applicable and use the approved recycling vendor or container. Keep equipment ventilation clear, match the manufacturer's temperature and humidity limits, and use approved cleaning methods for the device.

If you encounter suspected prohibited content during support, keep the affected workspace and evidence under the organization's incident procedure. Escalate to the designated manager instead of inspecting unrelated records. For a repair or replacement proposal, explain the warranty and data handling steps in plain language. Confirm the user's preferred update time, record the agreed action and follow up after they confirm the service works.

## Verify the current document before closing the support ticket (4.1 and 4.3) {#verify-current-document-before-ticket-closure}

In the [loaner-laptop capstone](/a-plus-start/#loaner-laptop-support-capstone), the backup report records a successful 07:00 UTC run. The user's worksheet was saved at 08:40 UTC. An alternate-location restore opens the 07:00 copy. The support request requires the later version, and the original device is still in approved custody.

**Decision.** Record the restored copy as readable and 100 minutes older than the required version. Keep the data task open. Have the backup owner verify an authorized source for the 08:40 version and restore a test copy to a separate destination. Ask the user to confirm the expected version and contents before changing the working copy. Keep the original in custody until recovery and handoff are verified.

In the ticket, give the resolved display issue and the open protection and recovery items their own statuses. Record the responsible owners, the next update time, and the evidence required before release. Keep private document content and credentials out of the ticket.

## Next Steps

You have now completed all nine A+ modules across both exams. Test your readiness with the [CompTIA A+ Practice Test](/a-plus-practice-test/), then review weak areas in [Operating Systems](/a-plus/operating-systems-windows-linux-macos/), [Security](/a-plus/security-threats-vulnerabilities-best-practices/), and [Software Troubleshooting](/a-plus/software-troubleshooting-windows-apps-malware/). Return to the [CompTIA A+ Course](/a-plus-start/) and explore more in [Courses and Playbooks](/courses-and-playbooks/).
