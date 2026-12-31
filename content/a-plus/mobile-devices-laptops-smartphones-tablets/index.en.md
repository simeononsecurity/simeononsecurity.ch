---
title: "CompTIA A+ (220-1201): Mobile Devices"
date: 2025-01-01
lastmod: 2026-12-31
weight: 1
toc: true
draft: false
description: "Master mobile devices for the CompTIA A+ 220-1201 Core 1 exam. Learn laptop hardware, accessories and connectivity, network connectivity, MDM, and mobile synchronization."
genre: ["CompTIA A+ Course", "Mobile Devices", "Laptops", "Hardware Fundamentals", "IT Support", "CompTIA Certification", "Help Desk", "Smartphones", "Tablets", "Computer Hardware"]
tags: ["CompTIA A+", "220-1201", "mobile devices", "laptops", "smartphones", "tablets", "USB-C", "Bluetooth", "MDM", "synchronization", "display components", "battery", "connectivity"]
cover: "/img/cover/comptia-a-plus-mobile-devices-illustration.webp"
coverAlt: "A modern workspace illustration with smartphones, tablets, and laptops on a sleek desk, featuring accessories like a USB-C hub and wireless charging pad, all against a dark background."
coverCaption: "Master Mobile Devices for the A+ 220-1201 Exam"
---

[Click Here to Return To the CompTIA A+ Course Page](/a-plus-start/)

**Mobile Devices** is **13%** of the **CompTIA A+ 220-1201 Core 1** exam. This module covers laptop hardware repair, accessories, connectivity, mobile device management, and synchronization. *Mobile support is daily work at any help desk, so know the parts and the settings cold.*

Laptops, smartphones, and tablets pack desktop power into sealed, compact bodies. You repair them with the right replacement parts, connect them with the right cables and radios, and manage them with policy. This module builds the hands-on knowledge you need to support users on the move.

## Laptop Hardware and Components

You replace failed parts inside laptops. Unlike desktops, laptop parts are small, often glued, and model-specific.

| Component | Replacement notes |
|-----------|-------------------|
| **Battery** | Lithium-ion, often glued in. A *swollen battery* is a fire risk and a mandatory replacement |
| **Keyboard** | Often riveted to the chassis on thin models |
| **RAM** | Uses **SODIMM** modules, smaller than desktop DIMMs |
| **Storage** | M.2 NVMe, 2.5-inch SATA, or soldered storage |
| **Wireless card** | Mini-PCIe or M.2 with antenna leads |

**If the battery swells, stop using and charging the laptop.** Leave the case closed and arrange qualified service under the manufacturer's damaged-battery procedure. Never press the case flat or pry out a swollen cell.

Always power down, unplug, and use an **ESD strap** before opening a laptop. *Document screw locations because they vary in length and placement.*

### Check replacement options (1.1)

| Symptom | Evidence before ordering |
|---|---|
| **Short battery runtime** | Compare full-charge capacity with design capacity and check recent power use |
| **One unresponsive key** | Compare the built-in keyboard with an external one and check whether the maker supplies individual keys |
| **Memory errors** | Check for removable modules versus soldered RAM and confirm the supported generation |
| **Failing hard disk drive (HDD)** | Confirm a verified backup and match the replacement solid-state drive (SSD) to the bay and interface |

*Consult the exact model's service guide before opening the case.* A soldered component often requires board-level service.

### Restore the wireless connection (1.1)

A laptop loses Wi-Fi range after a screen replacement. Compare the **signal strength** beside a working laptop at the same desk on the same network. A strong signal near the access point and a sharp drop across the room warrant an antenna check.

1. **Check the service manual** for antenna routing, connector labels and the battery isolation procedure. Stop if you see swelling, heat damage or torn leads.
2. **Isolate power** before handling the wireless card. Match each antenna lead to the labeled terminal and look for a cable pinched near the hinge. Follow the model's instructions for seating the connectors.
3. **Repeat the range test** after reassembly. Check camera, microphone and privacy shutter operation if the repair disturbed the display bezel.

*If both laptops lose signal at the same desk, check coverage before opening either laptop.*

### Verify privacy controls after service (1.1)

A **biometric reader** checks a physical trait such as a fingerprint. A **near-field scanner** reads a nearby compatible badge or tag. If a replacement palm rest includes both, confirm the part number and cable connections against the service guide. Have the owner test sign-in and use an approved test badge for the scanner.

For a **webcam** repair, compare the preview with the privacy shutter open and closed. Test the microphone separately with a short, nonsensitive recording. *A covered lens gives no assurance of a muted microphone.*

## Display Components

Laptop displays combine several layers you must identify.

- **LCD panel types** trade cost for quality: **TN** is cheap and fast but has poor angles, **VA** offers deep contrast, and **IPS** delivers the best color and viewing angles.
- **OLED** lights each pixel individually for true blacks and higher contrast.
- **Touchscreen digitizers** sit on top of the panel and convert touch into input.
- **Inverters** powered backlights on older CCFL displays, while modern panels use **LED backlights**.
- A **webcam and microphone** live in the top bezel, with **Wi-Fi antenna wires** routed through the display hinges.

## Accessories and Connectivity

You connect mobile devices with the right ports and protocols.

| Connection | Use |
|-----------|-----|
| **USB-C** | Reversible connector for data, video, and power delivery |
| **Lightning** | Older Apple connector for charging and data |
| **NFC** | Short-range tap for payments and pairing |
| **Bluetooth** | Wireless peripherals like headsets and keyboards |
| **Hotspot/Tethering** | Shares a phone's cellular data with other devices |

**USB-C with Power Delivery** charges laptops and phones over one cable. *Bluetooth pairing requires the device to be discoverable, then confirmed on both ends.*

### Choose a tablet accessory (1.2)

A field worker needs to sign forms and join calls. A **passive stylus** imitates a fingertip. For pressure-sensitive drawing, match the **active stylus** to the tablet's supported pen technology. Test both a light stroke and a firm stroke in a compatible app.

**Speakers** provide audio output. A **headset** adds a microphone and keeps incoming speech private. Select the input and output separately, then use a test call to verify both directions.

| Task | Accessory and check |
|---|---|
| **Point while typing** | A track point responds to pressure between the keys. A trackpad responds to finger motion and gestures on a flat surface |
| **Draw away from the screen** | A drawing pad maps pen movement to a display. Check which display receives the strokes |
| **Show a workbench** | Aim an external webcam at the work area. Select the external source and check framing in the preview before joining a call |

*For a shared desk, list the monitors, charging load and ports you need. Compare the dock or port replicator specifications against the list.*

## Mobile Network Connectivity

You configure how devices reach the internet and the carrier.

- **Cellular data** spans **3G, 4G/LTE, and 5G**. Newer generations support higher peak rates, but actual service depends on coverage, spectrum, device, and congestion.
- A **SIM** or **eSIM** holds the subscriber identity that authenticates the device on the carrier network.
- A **hotspot** turns the device into a Wi-Fi access point for other devices.
- **Airplane mode** changes radio settings for flights or troubleshooting. Check the device because Wi-Fi or Bluetooth might remain available or be turned back on separately.

**Location services** combine **GPS satellites** with **cellular and Wi-Fi positioning** for faster, indoor-capable location fixes. *Disabling GPS saves battery but breaks maps and find-my-device features.*
**Location services** combine **GPS satellites** with **cellular and Wi-Fi positioning** for faster, indoor-capable location fixes. *Disabling GPS can reduce location accuracy or delay a fix, while Wi-Fi or cellular positioning might still support approximate maps and device-finding.*

### Isolate a mobile data fault (1.3)

A phone loads a small test page in the office but loses service outdoors. Check the **active line** first. A removable SIM uses a physical card. An eSIM uses a downloaded carrier profile. On a dual-line phone, confirm which line supplies mobile data.

1. **Test Wi-Fi alone.** Disable cellular data, join an approved wireless network and load a fresh page. Record the result.
2. **Test cellular alone.** With permission and data allowance, turn off Wi-Fi and enable cellular data. Repeat the test. A failure only here directs attention to coverage, the selected line or the plan.
3. **Test sharing.** If the phone has data service and the plan permits tethering, enable a password-protected hotspot and connect one approved laptop. If only the laptop fails, check hotspot permissions and the laptop's connection. Turn sharing off and restore the original settings.

*Avoid deleting a carrier profile during a connectivity test.*

## Mobile Device Management and Synchronization

You manage fleets of devices with policy and keep their data in sync.

**Mobile Device Management (MDM)** pushes settings, apps, and security policy to corporate and **BYOD** (bring your own device) phones. MDM enforces passcodes, remote wipe, and encryption from a central console.

**Synchronization** keeps mail, calendar, and contacts consistent across devices. You sync to the cloud, to a desktop, or to an automobile.

| Sync target | Example |
|-------------|---------|
| **Cloud** | Microsoft 365, iCloud, Google |
| **Desktop** | Local backup over USB |
| **Automobile** | Contacts and media over Bluetooth or USB |

*Watch data caps because large syncs over cellular can cost the user money.*

## Additional Mobile Device Objective Details

Check for privacy and security hardware such as webcam shutters and biometric readers before replacing a display assembly. Near-field scanner hardware supports short-range card or tag reads. NFC also supports tap-to-pair and payment workflows.

A **docking station** adds power, displays, network, and peripherals through one connection. A **port replicator** exposes a smaller set of the device's ports. Trackpads, drawing pads, and track points provide alternate pointer or pen input. When Bluetooth pairing fails, enable Bluetooth on both devices, make the target discoverable, select the matching device, confirm the requested PIN, and test the connection.

## Match connector capability and location behavior (objectives 1.2 and 1.3)

Mini-USB and micro-USB are different connector formats with different physical shapes. USB-C describes a connector, not a guaranteed feature set. Confirm the port, cable, device, and charger support the required data rate, video mode, and USB Power Delivery before promising display output or fast charging.

Turning off GPS disables satellite positioning, but a device might still estimate location from Wi-Fi access points or cellular networks. Review the separate location permissions and provider settings for the application. Test using a non-sensitive app and record which service supplied the location.

### Test a managed app (1.3)

A personal phone receives work mail but shows an empty work calendar. Check the **work profile**, account, approved app and calendar sync policy before changing network settings. Policy often blocks calendar access from personal apps outside the profile.

**Practice check.** Create a fictional meeting in the approved work calendar over Wi-Fi. Verify the event appears under the same account on a second authorized client. If the meeting appears but a large cloud storage file stays pending on cellular, check the app's Wi-Fi-only transfer setting and data cap. *Keep work files inside approved storage.*

For a **corporate phone**, confirm the assigned device configuration and required business apps after enrollment. On a personal phone, check the scope of management before changing settings. Create a fictional **contact** in the approved work account and verify synchronization there. A missing entry in a personal address book often reflects a work profile restriction.

### Read an enrollment record (1.3)

A help desk expects an approved mail app on two enrolled Android phones. The **corporate-owned loaner** uses fully managed enrollment. The **personal phone** uses a managed work profile. Read the supplied console and device observations. [Microsoft Android enrollment guide](https://learn.microsoft.com/intune/fundamentals/platform-guide-android#enroll-devices)

| Device | Console and device observations |
|---|---|
| **Loaner** | Work app installed. Required settings have applied. A fictional mail item opens in the assigned account. |
| **Personal phone** | Enrollment succeeded. The work profile has no mail app. The personal profile has an app with the same name. The app deployment report has no assignment for this work profile. |

**Which device is ready?** The loaner passes this app and policy check. The personal phone still needs the proper work-profile assignment. Ask the deployment owner to verify the targeted group and synchronize the device after approval. Recheck the device's work profile and open a fictional mail item in the approved account. Keep the existing personal app and its data outside the test.

*Record enrollment, app assignment and successful work use as separate observations.* An enrolled device still needs the approved apps and settings for its management scope.

## Verify the loaner dock's cable requirements (1.2) {#verify-loaner-dock-cable-requirements}

In the [loaner-laptop capstone](/a-plus-start/#loaner-laptop-support-capstone), the laptop and dock both support DisplayPort over USB-C. The dock manual requires a video-capable host cable. The supplied inventory lists cable C1 for USB 2.0 data and charging only. Cable C2 is an approved cable for this dock's display function.

**Decision.** Select C2 for the display test. The connector shape and working keyboard establish physical connection and a data function. Video requires its own compatible path. Match the laptop port, dock, host cable, and display connection before choosing a replacement. [VESA DisplayPort over USB-C](https://www.displayport.org/displayport-over-usb-c/)

## Next Steps

Continue Core 1 with [Networking Fundamentals](/a-plus/networking-fundamentals-tcp-ip-wireless-protocols/) and [Hardware Components](/a-plus/hardware-components-cpu-ram-storage-motherboards/). When devices fail, apply [Hardware and Network Troubleshooting](/a-plus/hardware-network-troubleshooting-core1/). For a hardened mobile platform, read [how to install GrapheneOS](/guides/how-to-install-graphine-os/). Return to the [CompTIA A+ Course](/a-plus-start/) and review [tips for passing CompTIA exams](/articles/tips-and-tricks-for-passing-comptia-exams/).
