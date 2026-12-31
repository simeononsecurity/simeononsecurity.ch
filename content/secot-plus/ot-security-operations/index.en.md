---
title: "CompTIA SecOT+ (SOT-001): OT Security Operations"
date: 2025-01-01
lastmod: 2026-12-31
toc: true
draft: false
description: "Study SecOT+ SOT-001 operations. Reconcile asset records, align monitoring timestamps, and verify remediation and media disposal."
genre: ["CompTIA SecOT+ Course", "OT Security Operations", "Asset Inventory", "SIEM", "Vulnerability Management", "Threat Hunting", "Patch Management", "Operational Technology", "SOT-001", "Cybersecurity"]
tags: ["CompTIA SecOT+", "SOT-001", "asset inventory", "passive discovery", "active discovery", "configuration management database", "SIEM", "SOAR", "baselining", "threat hunting", "patch management", "compensating control", "software bill of materials", "vulnerability triage", "removable media scanning", "write blocker", "sanitization kiosk"]
cover: "/img/cover/comptia-secot-ot-security-operations-control-room.webp"
coverAlt: "A high-tech control room showing professionals analyzing network traffic and asset inventories on multiple screens, with a dark navy background and vibrant blue and green accents."
coverCaption: "Run Day-to-Day OT Security Operations"
---

**CompTIA launched SecOT+ SOT-001 on December 8, 2026.** This lesson follows domain 5 of the published version 2.1 exam objectives.

Use the [CompTIA SecOT+ page](https://www.comptia.org/en-us/certifications/secot/) for current exam details. The exercises help you practice OT decisions. They do not establish exam readiness.


[Click Here to Return To the CompTIA SecOT+ Course Page](/secot-plus-start/)

**OT Security Operations** accounts for **22%** of the SecOT+ (SOT-001) exam, making it the most heavily weighted domain. This is the daily work of keeping an OT environment secure. You discover and track assets, collect and analyze data, hunt for threats, and manage vulnerabilities in systems you often cannot simply patch. *Spend the most study time here. Visibility is the foundation, because you cannot protect an asset you do not know exists.*

OT operations differ from IT operations because uptime and safety constrain everything. You cannot reboot a turbine to apply a patch, so you lean on compensating controls and carefully scheduled downtime.

## Asset Inventory and Discovery

You cannot secure what you cannot see, so inventory comes first. You discover assets, create the inventory, validate it, and maintain it over time.

| Method | How It Works |
|--------|--------------|
| **Passive discovery** | Identifies assets by observing network traffic without probing |
| **Active discovery** | Identifies assets by querying or scanning them |
| **Manual discovery** | Identifies assets through physical inspection and records |

*Prefer passive discovery in OT. Active scanning can disrupt fragile devices, so you watch traffic rather than probe whenever possible.*

The inventory is only useful if it is rich and current.

- **Creation** builds the first complete list of assets.
- **Validation** confirms the inventory matches reality through walkdowns and cross-checks.
- **Maintenance** keeps the inventory accurate as assets change.
- **Key attributes** capture each asset's IP, MAC, model, firmware, location, and owner.
- A **software inventory** records installed software and versions on each asset.
- A **configuration management database (CMDB)** stores asset configuration and maps relationships between assets.
- A **collection management framework** documents what data is collected, from where, and how.

### Reconcile a replacement with the inventory (5.1)

A **panel replacement** keeps the previous IP address. Compare the work order with the nameplate and approved records before assigning the old device’s software history to the replacement.

| Record | Example entry |
|---|---|
| **System ID and function** | Packaging line, station B, operator display |
| **Physical location** | East site, packaging room, panel B |
| **Equipment identity** | Device type, vendor, model number, serial number and firmware version number from the replacement record |
| **Interfaces** | IP address, media access control address, connected switch port and approved service ports |
| **Ownership and support** | Line supervisor, supplier support date and obsolescence decision |

**Link software** to the new equipment record in the CMDB. Preserve the former unit’s retirement date. Update the collection plan with each log source, responsible analyst, retention period and expected reporting interval. Verify the first report carries the replacement identity.

**Identity check**. Use a stable system ID to group successive displays at station B. Give each physical unit its own asset record. The device type describes the equipment class. The vendor and model number identify the product family. The version number identifies the installed release.

**Connection check**. The media access control address identifies a network interface on the local link. A switch port locates the physical connection. A service port identifies a transport endpoint. Compare all three after replacement, since a reused IP address might conceal an outdated record.

## Data Collection and Analysis

You gather data from three layers and analyze it for signs of trouble. The exam groups log sources by where they live.

**Control system data** comes from the process itself.

- **Process logs** record control system events and values.
- **Change logs** capture configuration and logic changes.
- **Function codes** in protocols like Modbus reveal what command was issued.
- A **historian** holds time-series process data for trending.

**Interpretation check**. A recorded request carries a function code for a read operation. The code identifies the requested action. Look for a matching response before concluding data returned. Compare process records independently before drawing conclusions about equipment state.

**Network and boundary data** comes from the wire.

- A **packet capture (pcap)** records raw network traffic for analysis.
- **Syslog** forwards and stores log messages.
- **IDS**, **firewall**, **switch**, **router**, and **edge** logs show boundary activity.

**Host and security data** comes from endpoints and identity systems.

- **AAA and access logs** record authentication and authorization.
- **EDR** and **EPP** report endpoint activity and detections.
- **OS and application logs** and **identity logs** round out host visibility.

You centralize and act on this data with two platforms. **Security information and event management (SIEM)** aggregates and correlates security logs, and **security orchestration, automation, and response (SOAR)** automates security workflows.

You then turn data into detection.

- **Baselining** establishes normal behavior so deviations stand out.
- **Threat hunting** proactively searches collected artifacts for undetected threats.
- **Tuning** refines detection by adjusting **IDS rules**, **firewall rules**, **network performance monitoring**, **EPP and EDR policy**, and **SIEM and SOAR** logic to cut false positives.

### Investigate a repeated alert (5.2)

An **intrusion detection alert** repeats during each approved backup. The firewall permits the session, but the transfer lasts twice as long as usual. Compare the backup schedule, switch errors, router and edge device records, packet timing and application completion logs.

**Authentication, authorization and accounting (AAA)** answer separate questions. Who signed in, which actions were permitted and what use did the system record? Compare identity and access logs with endpoint activity and process change records. Preserve the time range, query, matching events and missing evidence as threat-hunting artifacts.

**Tune the right system.** Network performance monitoring tracks delay and errors. Correlate backup events in the SIEM before changing IDS rules. Review EPP policy and EDR policy separately for expected software and response actions. Use SOAR to gather context for review. Keep unexpected users, destinations and times visible.

**Network evidence**. Switch counters show local interface errors. Router records show changes to the forwarding path. An edge gateway records link interruptions at the site boundary. If the firewall allowed the approved transfer and a switch recorded new errors, investigate the link before changing firewall rules.

**Host evidence**. Compare operating system service events with the backup application’s completion record. Endpoint protection platform (EPP) logs show prevention decisions. Endpoint detection and response (EDR) records help reconstruct process activity. If prevention interrupted an approved job, review EPP policy with the software owner. Check EDR response policy separately for actions affecting workstation availability.

### Align an OT event timeline (5.2)

A process display reported a timeout during an approved transfer from 10:15:00 to 10:15:15 UTC. In this example, the display's clock was nine seconds slow. The switch and log collector use synchronized UTC. Use the measured offset from the same observation window and keep the original timestamps in your record.

| Supplied record | Displayed time | Time on the shared timeline |
|---|---|---|
| Switch records new receive errors on the monitored path | 10:15:01 UTC | 10:15:01 UTC |
| Display records an application timeout | 10:14:58, local clock | 10:15:07 UTC |
| Collector receives the timeout record | 10:15:20 UTC | 10:15:20 UTC |

**Expected reading.** The switch errors preceded the timeout by six seconds. The collector received the record 13 seconds after the corrected event time. The order supports investigating the monitored link. Confirm the switch interface carries the affected traffic and compare the application's recovery record before attributing the timeout.

**Tuning decision.** The reviewer finds an alert grouped by collector receipt time instead of event time. Test the revised correlation rule with the late record and a separate timeout whose corrected event time is 10:15:42 UTC. The first belongs to the transfer window. The second stays visible as a separate alert. Flag unsynchronized sources as uncertain when the offset is missing or stale. [NIST Guide to Operational Technology Security, time synchronization](https://nvlpubs.nist.gov/nistpubs/SpecialPublications/NIST.SP.800-82r3.pdf)

## Vulnerability Management

You find weaknesses, decide which matter, and confirm they are fixed. You identify vulnerabilities through both **external** and **internal** assessment.

You detect them with three approaches, choosing the least disruptive for the asset.

- **Passive detection** finds vulnerabilities by observing traffic and configurations.
- **Active detection** scans or probes a system directly.
- **Derived detection** infers vulnerabilities from inventory and known advisories.

You source vulnerability data from a **software bill of materials (SBOM)**, **vendor advisories**, and the **National Vulnerability Database (NVD)**.

You then triage by real exposure, not raw score alone.

| Factor | Question It Answers |
|--------|---------------------|
| **Exposure** | How reachable is the asset by a threat? |
| **Relevance** | Does the vulnerability apply to this configuration? |
| **Exploitability** | How easily can the flaw be used? |
| **Severity** | How serious is the flaw on its own? |
| **Impact** | What happens to the process if it is exploited? |

After remediation, **remediation verification** confirms the fix actually resolved the issue.

**Triage example (5.4)**. An external vendor bulletin names a library in a supplier’s software bill of materials. Internal inventory confirms the affected build on a critical station. A second station runs a release the supplier excludes. Prioritize the first station by exposure and process impact. Retain the exclusion evidence for the second and reopen the review if its build changes.

**National Vulnerability Database (NVD)** records provide standardized vulnerability descriptions and severity information where available. Use the entry to identify the issue, then check vendor release notes and local configuration for applicability. A missing score leaves severity uncertain.

## Patching and Remediation

Patching OT is hard, so you evaluate every fix before you touch production. You first confirm the patch is viable.

- **Availability** asks whether a patch even exists.
- **Applicability** asks whether it applies to your version and configuration.
- **Viability** asks whether you can deploy it without breaking the process.
- **Dependency** asks what else must change for the patch to work.

When a patch is not viable, you reach for alternatives and disciplined process.

- A **mitigating control** reduces the impact of a vulnerability when patching is not possible.
- A **compensating control** substitutes for an impractical primary control.
- **Version management** tracks software and firmware versions.
- **Stakeholder coordination** aligns engineers, operators, and owners before a change.
- **Scheduling downtime** arranges maintenance windows to apply changes safely.
- **Testing** and **process validation** prove the change works and the process still runs correctly.
- A **rollback plan** prepares a way to revert a change that fails.

*When you cannot patch a vulnerable PLC, you wrap it in compensating controls such as tighter segmentation and monitoring. The risk is reduced even though the flaw remains.*

**Remediation timeline (5.3)**. Operations schedules planned downtime after batch completion. Engineering confirms spare and backup availability, rehearses the restore and records the recovery time. If the implementation window leaves too little time for rollback, defer the change and document temporary controls, owner and review date.

**Check the patch dependency (5.3).** A patch applies to the installed release and requires runtime 4. The approved operator application supports only runtime 3. Record the patch as available and applicable, with deployment blocked. Ask the supplier to confirm a supported combination and have operations validate its readings and alarms on representative equipment before scheduling the change.

**After implementation**, compare the installed build with the supplier’s fixed release. Ask operations to validate expected readings and alarm behavior under the approved test plan. Keep the ticket open if either the software check or process check fails.

**Implementation record**. During the authorized window, the change owner records the starting version, approved package, responsible technician and actual start time. Compare progress with the rollback deadline. If validation will run past the decision point, invoke the approved change plan while enough time remains for recovery.

## Portable and Mobile Device Security

Removable media and portable tools are a major OT threat vector, so you control them tightly across their whole life cycle.

For **removable media**, you apply a chain of controls.

- **Scanning kiosks** and **anti-malware** check media for malware before use.
- **Dedicated devices** are reserved for a single purpose to limit cross-contamination.
- **Authorization**, **tracking**, and **procurement** control which media enter the environment.
- **Tamper-proofing**, **secure storage**, and a **write blocker** protect integrity and evidence.
- **Sanitization**, **destruction**, and **data loss detection** handle media at end of life.

For **mobile devices**, you manage who and what connects.

- Devices include **corporate** and **third-party** hardware, **calibration equipment**, **phones**, **tablets**, and **wearables**.
- **Device-to-network authentication** verifies device identity during admission. Authorization determines where and when the device may connect.
- **Security validation** and **posture checks** confirm a device meets requirements before it connects.
- **External connections** are controlled whether **persistent** or **temporary**, and **geolocation** can restrict where a device is allowed to operate.

### Decide whether to admit a field kit (5.5)

A **third-party laptop** arrives with a calibration tool and a sealed drive. Match the seal number and condition to custody records. Hold mismatched media for review. Check corporate-owned and contractor compute devices against the approved posture requirements, including support status and protection updates.

**Device and network authentication** work in both directions. Verify the device credential and the intended network identity where supported. Expire temporary access after the job and review persistent connections on a schedule. Geolocation adds context but does not establish identity.

**Check the work order separately from the certificate (5.5).** A contractor's laptop presents a valid certificate and meets posture requirements. The work order approves Area A, and the request is for Area B. Deny the requested access and record the device, approved area and access window. Refer the mismatch to the authorization owner.

**Data loss detection** applies throughout use. Compare authorized transfers with recorded exports. Use a write blocker when preserving original evidence, track custody in secure physical storage and verify sanitization or destruction at retirement.

### Follow a drive from purchase to retirement

**Procurement and authorization**. Buy serialized drives through an approved supplier. Assign each drive to a custodian and permitted purpose. A controlled kiosk separates media inspection from the destination workstation. Anti-malware software checks the contents for known threats. Hold media when the scan fails or protection data is out of date.

**Retirement**. Verified sanitization removes access to prior data to the required assurance level. Destruction renders the medium unusable. Select the approved method for the medium and sensitivity, then record the result against the serial number.

**Check a retirement receipt (5.5).** A sample register lists drive D17 for sanitization and D71 for destruction. The service report confirms successful sanitization of D17. A destruction receipt also lists D17. Should you close both records?

**Keep D71 open.** The receipt names a different drive. Record the verified sanitization of D17 and flag the unexpected destruction entry for review. Ask the custodian to reconcile both serial numbers with the transfer log and obtain evidence for D71 before marking the drive destroyed.

**Field equipment**. Confirm the calibration tool’s service status and approved interface before trusting its readings. Check camera restrictions on phones, local storage of work orders on tablets and wireless synchronization on wearables. A device without a direct plant network connection still carries a risk of unintended recording or transfer.

## Final SOT-001 objective expansion: software inventory and verification

Track software and firmware as part of the asset inventory, including version, source, owner, and support status. Configuration management records the approved baseline and the observed deviation. Before remediation, validate the vulnerability with vendor advisories, asset context, passive observations, or an approved low-impact check. Coordinate the change with operations, test the fix in a representative environment when feasible, and verify the resulting version or control state. Include portable, removable, mobile, and externally connected devices in the authorization and inspection process.

Use the [final CompTIA SecOT+ objectives](https://www.comptia.org/en-us/certifications/secot/) as the current checklist.

## Track obsolete assets, spares, and mobile accessories (5.1, 5.3, and 5.5)

Maintain an obsolescence record for each OT asset: vendor support status, replacement lead time, known vulnerabilities, compensating controls, owner, and planned disposition. Before scheduled downtime, confirm that a compatible spare has the right model, firmware, interfaces, and approved configuration. A spare that has not been validated might prolong an outage.

For unsupported equipment, include the panel, enclosure, wiring, power, environmental conditions, and maintenance access in the replacement decision. Record whether the spare fits the physical installation and whether the approved configuration restores the required process function. A catalog match alone does not establish operational compatibility.

For portable or mobile devices, inventory approved accessories and interfaces as well as the device. Confirm that adapters, removable media, chargers, and diagnostic attachments meet site safety, isolation, and malware-control requirements. Record who approved each accessory and the work area where it is allowed.

## Count independent observations during recovery (5.2) {#count-independent-recovery-observations}

In the [recovery tabletop](/secot-plus-start/#return-to-service-tabletop), the restored display and an analyst dashboard both show a fresh process value at 09:24 UTC. Their audit details cite observation P17 from the same feed. The exercise plan requires a fresh comparison from an approved independent source before release.

**Decision.** Record one underlying observation and two views. Preserve the source ID and timestamps. Ask operations for a current observation from the approved independent source and a comparison with the display. Keep the comparison open if the time interval, source lineage, or result is missing.

## Next Steps

With operations running, continue to [OT Incident Management](/secot-plus/ot-incident-management/) to prepare for when prevention fails. Return anytime to the [CompTIA SecOT+ Course](/secot-plus-start/).
