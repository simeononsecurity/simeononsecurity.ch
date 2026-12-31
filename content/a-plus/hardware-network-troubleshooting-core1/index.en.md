---
title: "CompTIA A+ (220-1201): Hardware and Network Troubleshooting"
date: 2025-01-01
lastmod: 2026-12-31
weight: 5
toc: true
draft: false
description: "Master hardware and network troubleshooting for the CompTIA A+ 220-1201 Core 1 exam. Diagnose motherboards, RAM, CPUs, power, drives, displays, mobile devices, printers, and networks."
genre: ["CompTIA A+ Course", "Troubleshooting", "Hardware Diagnostics", "Network Troubleshooting", "IT Support", "CompTIA Certification", "Help Desk", "Computer Hardware", "Diagnostics", "IT Fundamentals"]
tags: ["CompTIA A+", "220-1201", "troubleshooting", "POST", "RAID", "S.M.A.R.T.", "display issues", "mobile troubleshooting", "printer issues", "network issues", "diagnostics", "hardware repair"]
cover: "/img/cover/comptia-a-plus-hardware-network-troubleshooting.webp"
coverAlt: "An illustration of a technician diagnosing computer hardware and network issues, with motherboards, RAM, and network graphs visible on a desk and screen."
coverCaption: "Master Hardware and Network Troubleshooting for the A+ 220-1201 Exam"
---

[Click Here to Return To the CompTIA A+ Course Page](/a-plus-start/)

**Hardware and Network Troubleshooting** is **28%** of the **CompTIA A+ 220-1201 Core 1** exam, tied with two Core 2 domains for the largest listed percentage across the two exams. This module covers the troubleshooting methodology and how to diagnose hardware, displays, mobile devices, printers, and networks. *The exam tests process as much as parts, so learn the methodology in order.*

Troubleshooting is the skill that defines a good technician. You follow a repeatable process, read the symptoms, form a theory, and prove it before you replace anything. This module turns scattered symptoms into a reliable diagnosis.

## The CompTIA Troubleshooting Methodology

**Exam scope (5.1–5.6).** The claim below about an exact exam sequence is outdated. CompTIA explicitly excludes the methodology from testing. *Use the sequence for support work and practice diagnosis across the six groups of faults.*

You follow these steps in order on every problem. *The exam expects this exact sequence.*

1. **Identify the problem.** Gather information, question the user, and back up data before changes.
2. **Establish a theory** of probable cause. Question the obvious.
3. **Test the theory** to confirm it. If it fails, form a new theory or escalate.
4. **Establish a plan** of action and identify potential effects.
5. **Implement the solution** or escalate as needed.
6. **Verify full functionality** and apply preventive measures.
7. **Document** findings, actions, and outcomes.

## Motherboard, RAM, CPU, and Power Issues

You read the symptoms of core component failure.

| Symptom | Likely cause |
|---------|--------------|
| **POST beep codes** | RAM, GPU, or CPU not detected |
| **No power, no fans** | Dead PSU or wall power |
| **Random shutdowns** | Overheating or failing PSU |
| **Burning smell** | Failed PSU or component |
| **Swollen capacitors** | Failing motherboard |
| **Continuous reboots** | RAM, overheating, or corrupt firmware |

*Overheating often traces to dust, failed fans, or dried thermal paste.*

**Safety check (5.1).** A burning smell, smoke or a swollen capacitor takes priority over reproducing a crash. Stop testing, follow site safety procedures and disconnect power only if safe. Keep a suspect power supply closed. For a blank screen with POST beeps and no hazard signs, match the exact pattern to the model's service guide before choosing a part.

### Compare power and performance symptoms (5.1)

| Observation | Safe first check |
|---|---|
| **No lights or fans** | In the absence of damage or odor, verify the outlet, power lead and external switch before considering an internal fault |
| **Sluggish performance followed by shutdown** | Compare temperature and fan readings with the service limits. A processor reducing speed as temperature rises suggests thermal throttling |
| **New rattling noise** | Stop and isolate power before inspecting for a loose panel or cable near a fan. Follow the drive precautions below for clicking or grinding |
| **One application crashes** | Compare a known-good document with the failing file. Crashes across unrelated programs warrant broader memory and system checks |
| **Crash screen after a memory upgrade** | Record the exact stop code and module details. Check slot placement and run the manufacturer's memory diagnostic if safe |

*For a clock resetting only after external power loss, compare firmware time with operating system time before replacing the clock battery.*

## Drive and RAID Issues

**Stop on mechanical distress.** The immediate backup advice below applies only when a drive is safe to read. Repeated clicking or grinding warrants a recovery decision first.

You catch storage failure before data is lost.

- **Grinding or clicking noises** signal a failing mechanical HDD. Back up immediately.
  - **Never start a backup on a drive showing mechanical distress.** Occasional soft clicks during normal reads differ from new, repeated hard clicks or grinding.
  - **For a suspect standalone drive**, stop access and power down safely. Check existing backups from another system. If any needed files lack a verified copy, escalate for recovery before anyone powers the drive back on.
- **S.M.A.R.T. failures** warn that a drive is degrading.
- **RAID not found** points to a failed controller or member drive.
- **Slow read/write** suggests a dying drive or full disk.
- **Bootable device not found** means a missing or failed boot drive.

### Protect the only copy (5.2)

**Repeated clicking or grinding** from a drive holding the only copy of critical data calls for a stop. Avoid further boot attempts, lengthy scans or an ordinary file backup on a mechanically failing disk. Escalate for recovery and locate existing backups.

A **missing boot device** after firmware service also warrants a boot order check. If the controller still lists every member but the OS sees no array, record controller status, LED indications, member identifiers and recent changes. Preserve the configuration. *Do not initialize drives or force a rebuild from an alarm alone.*

A **S.M.A.R.T. failure** means the drive's self-monitoring system has reported a health problem. Preserve the alert, check recovery options and plan replacement. A passing status offers no guarantee against sudden failure. For longer read or write times, compare response time under a similar workload and check for controller errors before drawing a conclusion.

**IOPS** counts input/output operations per second. Compare similar workloads and request sizes. A drop in IOPS during a rebuild has a different explanation from a drop accompanied by new read errors or data corruption.

**Case check.** A drive bay shows an amber light and the controller sounds an alarm. Match the LED pattern to the model's guide and read the controller event log. A degraded array still serving files differs from an offline array with missing members. Record the affected bay and array state before escalation.

For **unexpected data loss or corruption**, suspend writes to the affected volume and preserve available logs. Confirm the last known good backup and arrange recovery to a separate destination. If the controller sees a healthy volume but the OS lacks a drive letter or mount point, inspect the OS storage view without formatting the volume.

## Display and Video Issues

You diagnose what the user sees on screen.

| Symptom | Cause |
|---------|-------|
| **Dead pixels** | Failed individual pixels |
| **Burn-in** | Static image ghosted on OLED |
| **Dim image** | Failing backlight or inverter |
| **Flickering** | Loose cable or failing panel |
| **Distorted geometry** | Wrong resolution or failing GPU |
| **No image, power on** | Cable, input source, or GPU |

### Separate projector faults (5.3)

A projector shows a fuzzy image and a sharp internal menu. Check the **source resolution**, scaling and cable before adjusting the lens. If both menu and image look fuzzy, check focus and projection distance. For a flashing image, compare a known-good cable at a supported refresh rate.

**Intermittent shutdown** with a temperature warning points toward airflow. Let the unit cool according to the manual. Check vent clearance and filter condition before the next test. Stop if the warning returns.

| Report | Comparison before replacing parts |
|---|---|
| **No projected image** | Select the connected input and check the internal menu. On a lamp model, review the lamp indicator and service hours. Follow the cool-down and service instructions for a failed bulb |
| **Wrong colors** | Compare the built-in color pattern with a known-good source and cable. A normal pattern directs attention to the input path or source settings |
| **Silent HDMI playback** | Confirm the display has speakers or an audio output. Check the selected playback device and mute settings at both ends |
| **Cropped or stretched picture** | Match native resolution and aspect ratio. Check scaling and overscan if the edges still disappear |
| **Fixed spot or faint logo** | Compare solid colors from a built-in test. One fixed dark pixel differs from a persistent outline of earlier content |
| **Dim picture** | Compare brightness and power-saving settings before considering lamp wear or a backlight fault |

*Repeat the user's presentation with the original input, image and audio after correcting a setting.*

## Mobile Device Hardware Issues

**Stop using a swollen device.** Avoid pressing on the case, charging the battery or attempting routine disassembly. Follow the manufacturer's damaged-battery procedure and arrange qualified service.

You handle the special risks of sealed devices.

- A **swollen battery** is a fire hazard. Stop using the device and replace it.
- **Cracked screens** need digitizer and panel replacement.
  - **Check the model's service guide.** Replace both together only if the repair requires a complete assembly or both parts have failed. A crack alone proves neither touch sensor nor display panel failure.
- **Liquid damage** calls for power-off and professional cleaning.
- **Poor battery life** can mean a worn battery or a rogue app.
- **Overheating** points to heavy load, a failing battery, or a charging fault.

**Liquid exposure** warrants a stop even if the screen still works. Disconnect external power only when safe, leave the device off and arrange qualified service. Avoid charging or repeatedly testing a wet device.

### Test touch input (5.4)

**Broken glass** alone does not identify which layers failed. Follow the service procedure for safe handling and module replacement. For an intact screen with cursor drift, compare finger and stylus input in two apps. A fault confined to the stylus warrants a tip, power and compatibility check. Drift in the same area with both inputs warrants a digitizer or calibration check.

**Charging faults** need a visual check first. Stop using a damaged port or swollen device. For an undamaged phone, compare a known-good compatible charger and cable. If an app still fails to install after charging, check available storage, device policy and OS compatibility.

### Compare two mobile users (5.4)

Two phones share an office. One loses connectivity. Compare **Wi-Fi and cellular service** separately at the same location with an approved test page. If both phones lose Wi-Fi while cellular service works, check the access point. If one phone alone fails, check its radio settings and managed network profile.

For **poor battery health or degraded performance**, compare the battery health report, recent app activity and available storage. If a device feels unusually hot, stop charging and follow the manufacturer's safety guidance. An unfamiliar app with a security alert warrants the **malware response procedure**. Isolate the phone as policy directs and contact the security team before removing apps or resetting the device.

## Network Issues

You isolate connectivity problems from the device outward.

| Symptom | Likely cause |
|---------|--------------|
| **No connectivity** | Cable, NIC, or DHCP failure |
| **Intermittent drops** | Loose cable or wireless interference |
| **Slow speeds** | Congestion, bad cable, or duplex mismatch |
| **High latency/jitter** | Congestion or weak signal |
| **APIPA address (169.254.x.x)** | DHCP server unreachable |
| **Limited connectivity** | Wrong IP, gateway, or DNS |

Build the underlying knowledge in [Networking Fundamentals](/a-plus/networking-fundamentals-tcp-ip-wireless-protocols/).

### Read a call report (5.5)

Two example **VoIP** calls average 60 ms of one-way delay. One stays near 60 ms. The other alternates between 20 and 100 ms. The second call has higher **jitter**, or variation in delay, and risks gaps in speech even at the same average latency.

If only wireless calls suffer, compare a wired call at the same time and check for interference. If switch logs show repeated link-up and link-down events, investigate **port flapping** along the wired path. A stable link with rejected sign-ins calls for an authentication check instead.

**Practice check.** During an outage, both wired and wireless users still reach a local printer. Compare access to the gateway and an approved external service, then check name resolution and the router's provider link history. If the provider link repeatedly drops while local traffic continues, include the timestamps in the service ticket.

For **slow transfers**, compare the same file and destination over a wired link and Wi-Fi. Check negotiated link speed, errors and channel use. If wireless interruptions coincide with nearby equipment cycling on, repeat the comparison farther away. *Change one condition per test.*

## Printer Issues

You resolve the common print faults.

- **Paper jams** trace to worn rollers, wrong paper, or debris.
- **Faded prints** mean low toner or ink.
- **Ghosting** points to a failing drum or fuser.
- **Garbled output** means a wrong or corrupt driver.
- **No connectivity** points to network, queue, or spooler problems.

### Isolate a print fault (5.6)

| Observation | First comparison |
|---|---|
| **Frozen queue** | A clean internal test page moves attention to the workstation, server queue or connection |
| **Lines on copies** | A clean flatbed copy and a streaked feeder copy point to the narrow feeder glass |
| **Several sheets feed together** | Compare dry, supported paper with the original stack and inspect the separation pad |
| **Double or echo images** | Repeated marks on an internal page warrant a check against the model's defect spacing chart |
| **Missing tray or wrong orientation** | Compare installed options and job settings with the device configuration |
| **Staple jam or failed hole punch** | Compare a plain job with a finished job if the mechanism is safe to operate |

### Check a stalled print job (5.6)

| Symptom | Next check |
|---|---|
| **Multiple pending jobs** | Watch the first job and the page counter. A progressing queue differs from a paused queue or a job held for badge release |
| **No paper pickup** | Check tray selection, guides, media type and pickup roller condition. Follow the model's procedure for any jam |
| **Speckling or lines on prints** | Compare the internal test page with a workstation job. Marks on both warrant a consumable and paper-path check |
| **Faded output** | Compare a normal-quality test page with economy mode. Check toner or ink and run the model's print-quality test |
| **Garbled text** | Compare the printer's internal page with an approved test file using the correct driver and page language |
| **Unreachable printer** | Verify local device status, link indication and the queue's destination against the current printer configuration |

*Stop on grinding noises. Follow the manufacturer's shutdown and jam-clearance instructions before further tests.*

## Additional 220-1201 Troubleshooting Objective Details

Use the symptom, then select a safe first check before replacing parts.

| Objective | Additional symptoms to recognize | Useful first checks |
|---|---|---|
| 5.1 Core components | Proprietary crash screen, application crashes, inaccurate system date or time | Record the code, review temperatures and event details, then check the CMOS battery when clock settings reset |
| 5.2 Drives and RAID | Status LEDs, low IOPS, audible alarms, missing array or missing OS drive | Check drive health, cable or controller state, and array membership before rebuilding |
| 5.3 Displays and projectors | Burnt-out lamp, wrong color, audio fault, incorrect sizing, intermittent projector shutdown | Confirm input, cable, resolution, lamp status, and supported audio path |
| 5.4 Mobile devices | Improper charging, damaged port, malware, cursor drift, install failure, stylus fault | Check charger and port condition, touch calibration, OS storage, app source, and device policy |
| 5.5 Networks | Poor VoIP quality, port flapping, interference, intermittent internet | Compare local and upstream links, port counters, channel conditions, packet loss, latency, and authentication logs |
| 5.6 Printers | Lines, paper-feed and multipage misfeeds, queue backlog, speckling, grinding, finishing faults, wrong orientation, missing tray | Check consumables, rollers and guides, job settings, device logs, queue state, and staple or punch mechanism |

A symptom does not prove a specific component failed. Capture the user's impact, reproduce within the allowed support scope, test one likely cause at a time, and confirm the original task works after repair.

## Exam Scope Note

CompTIA includes troubleshooting skills in its job-role description, but the 220-1201 objectives state that the seven-step troubleshooting methodology is not a formal exam objective. Keep using the sequence in this lesson as a sound support workflow. For exam study, prioritize the scenario-based symptoms and component faults in the numbered Hardware and Network Troubleshooting objectives.

## Isolate the loaner display fault (5.3) {#isolate-loaner-display-fault}

In the [loaner-laptop capstone](/a-plus-start/#loaner-laptop-support-capstone), the monitor displays the loaner's desktop over a verified direct video connection. Over the dock, the keyboard and charging work with cable C1, while the monitor reports no signal. Replacing only the dock-to-laptop cable with C2 restores the external picture, keyboard, and charging on the same laptop, dock, and monitor.

**Decision.** Record the failure on the original dock cable path. The approved cable matches the required video capability and the supplied substitution result. Keep the existing dock, monitor, and laptop assigned to the ticket. Confirm the selected input and repeat the expected picture, keyboard, and charging checks after reconnecting.

## Next Steps

You have now finished all five Core 1 domains. Move into Core 2 with [Operating Systems](/a-plus/operating-systems-windows-linux-macos/), then [Software Troubleshooting](/a-plus/software-troubleshooting-windows-apps-malware/) for the software side of diagnostics. Review [Hardware Components](/a-plus/hardware-components-cpu-ram-storage-motherboards/) and [Mobile Devices](/a-plus/mobile-devices-laptops-smartphones-tablets/). Return to the [CompTIA A+ Course](/a-plus-start/).
