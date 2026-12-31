---
title: "CompTIA A+ (220-1201): Hardware Components"
date: 2025-01-01
lastmod: 2026-10-21
weight: 3
toc: true
draft: false
description: "Master hardware for the CompTIA A+ 220-1201 Core 1 exam. Learn cables and connectors, RAM, storage devices, motherboards and CPUs, power supplies, and printers."
genre: ["CompTIA A+ Course", "Computer Hardware", "Motherboards", "CPU", "Storage", "IT Support", "CompTIA Certification", "Help Desk", "Hardware Fundamentals", "PC Building"]
tags: ["CompTIA A+", "220-1201", "hardware", "RAM", "DDR", "SSD", "NVMe", "RAID", "motherboard", "ATX", "CPU", "BIOS", "UEFI", "power supply", "printers", "cables", "connectors"]
cover: "/img/cover/comptia-a-plus-hardware-components-overview.webp"
coverAlt: "An illustration of computer hardware components including a motherboard, RAM modules, HDDs, SSDs, and various cables with connectors against a dark background."
coverCaption: "Master Hardware Components for the A+ 220-1201 Exam"
---

[Click Here to Return To the CompTIA A+ Course Page](/a-plus-start/)

**Hardware** is **25%** of the **CompTIA A+ 220-1201 Core 1** exam, the largest Core 1 domain. This module covers cables, RAM, storage, motherboards, CPUs, power supplies, and printers. *This domain is the hands-on heart of A+, so learn the parts by sight and by spec.*
**Hardware** is **25%** of the **CompTIA A+ 220-1201 Core 1** exam, a major Core 1 domain. This module covers cables, RAM, storage, motherboards, CPUs, power supplies, and printers. *This domain is the hands-on heart of A+, so learn the parts by sight and by spec.*

**Weight clarification:** Hardware is 25% of Core 1, but Hardware and Network Troubleshooting is the largest Core 1 domain at 28%. Use the current objective table on the [A+ course hub](/a-plus-start/) to prioritize study time.

For print workflows, PCL is a printer-control language commonly associated with broad compatibility, while PostScript describes page content with a device-independent page-description language. Verify the supported driver and rendering behavior for the actual printer. An automatic document feeder (ADF) processes a stack of pages; a flatbed scans an item placed on the glass. Multipart forms require impact printing because physical strikes create the copies. Confirm paper type and printer capability before sending a job.

Hardware is the physical foundation of every system you support. You pick the right RAM, install the correct drive, seat a CPU without bending pins, and size a power supply that will not fail under load. This module covers the components you touch every day.

## Choose a display (3.1)

**Resolution** counts pixels across and down. **Pixel density** measures how tightly pixels fit. At the same resolution, a smaller screen has more pixels per inch. Two screens with the same pixel count still differ in motion, contrast and color.

A **liquid crystal display (LCD)** controls how much light from a backlight passes through each pixel. Compare panel design and backlight design separately. For example, an IPS panel and a Mini-LED backlight work together in some displays.

| Technology | What to compare |
|---|---|
| **TN** (twisted nematic) LCD | Color shifts when viewed from an angle |
| **IPS** (in-plane switching) LCD | Color consistency across viewing angles |
| **VA** (vertical alignment) LCD | Contrast between dark and bright areas |
| **Mini-LED** | Zones of small backlight LEDs behind an LCD. Bright objects sometimes produce halos |
| **OLED** | Individual pixels emit light and switch off for black |

*For a shared design station, compare viewing angles and measured color gamut before choosing by refresh rate alone.*

A **digitizer** reports touch coordinates independently of image generation. An older LCD with a fluorescent backlight uses an **inverter** to power the lamp. A working touch response tells you little about the backlight.

A display with a **120 Hz refresh rate** refreshes up to 120 times per second. A **color gamut** describes the range of colors the panel reproduces. For print proofing, compare measured coverage of the required color space. A higher refresh rate alone tells you nothing about color coverage.

## Cables and Connectors

You match each cable to its job.

| Cable | Use |
|-------|-----|
| **Cat 5e/6/6a** | Copper Ethernet, RJ45 connector |
| **Fiber (single-mode)** | Long distance, SC/LC connectors |
| **Fiber (multimode)** | Short distance, higher bandwidth |
| **USB-C** | Reversible data, power, and video |
| **SATA** | Internal drive data |
| **HDMI/DisplayPort** | Digital video and audio |

**Single-mode fiber** carries one light path over long distances. **Multimode fiber** carries many paths over short runs inside a building.

### Identify an unfamiliar plug (3.2)

| Connector | Recognition clue |
|---|---|
| **RJ11 and RJ45** | Narrow telephone plug versus a wider eight-position Ethernet plug |
| **F-type** | Threaded coaxial connector |
| **ST, SC and LC** | Twist-lock fiber plug, rectangular push-pull plug and smaller latched plug respectively |
| **Mini-USB and Micro-USB** | Older Mini-B plug has a taller body than the flatter Micro-B plug |
| **Lightning and USB-C** | Exposed contact pads on a Lightning plug versus contacts inside a USB-C plug |

*Check the signal at both ends.* A digital-only **DVI-D** source needs active conversion for an analog **VGA** display. A plug adapter alone supplies no conversion. Select fiber by the transceiver, distance and required data rate. Multimode fiber has no general bandwidth advantage over single-mode fiber.

### Match the cable to the run (3.2)

A **punchdown block** uses metal contacts to cut through insulation and grip individual copper conductors. For a straight-through Ethernet run, match the termination diagrams at both ends. **T568A** puts the green pair on pins 1 and 2. **T568B** puts the orange pair there. Verify the finished wire map with a cable tester.

**Cable category** specifies transmission performance. For a standard 100 m copper channel at 10 gigabits per second, select Cat 6A components throughout. Choose the jacket separately. A direct-burial twisted-pair cable suits underground exposure where permitted. Shielding alone gives no burial rating.

| Equipment | Connection decision |
|---|---|
| **External drive** | USB 2.0 High Speed signals at 480 Mb/s and USB 3.0 SuperSpeed at 5 Gb/s. A USB 2.0 hub limits the link even with a faster drive |
| **Thunderbolt dock** | Verify Thunderbolt support on the host and cable. A USB-C plug also fits ports limited to USB data |
| **Legacy serial console** | A nine-pin DB9 connector often carries RS-232 serial data. Match the pinout and electrical interface before selecting an adapter |
| **SATA enclosure** | eSATA provides an external SATA data connection. Standard eSATA requires separate power |

*Check the whole connection path before promising a transfer rate or a second display.*

## RAM Characteristics

You install the right memory for the board and workload.

- **DIMM** modules go in desktops, **SODIMM** modules go in laptops.
- **DDR generations** are not interchangeable: **DDR3, DDR4, and DDR5** use different notches and voltages.
- **ECC** (Error-Correcting Code) RAM detects and fixes memory errors in servers, while desktops use **non-ECC**.
- **Channel configuration** (single, dual, quad) boosts bandwidth when you populate matched slots.

*Install matched pairs in the correct colored slots to enable dual-channel mode.*

**Check capacity and channel mode separately (3.3).** A compact desktop uses DDR4 SODIMMs. Its manual assigns slots A1 and A2 to one channel and B1 and B2 to the other. Two matching 8 GB modules in A1 and A2 give 16 GB, but diagnostics report single-channel mode. The manual specifies A2 and B2 for two modules.

**Expected result.** Follow the service guide to isolate power and protect against static discharge before moving the A1 module to B2. Expect 16 GB again, now in dual-channel mode. Each channel has one module. If diagnostics report only 8 GB, check which slot detected a module before proceeding.

**Does DDR5 meet the ECC requirement (3.3)?** A desktop workstation requires system-level ECC. A quote lists a non-ECC DDR5 module with on-die ECC. Reject the substitution. On-die correction protects data inside each memory chip. Before approving the build, verify support for the ECC module, processor, motherboard and firmware together. [Kingston ECC memory guide](https://www.kingston.com/en/blog/servers-and-data-centers/what-is-ecc-memory-ssd-enterprise)

## Storage Devices

You choose storage by speed, interface, and form factor.

| Drive | Interface | Speed |
|-------|-----------|-------|
| **HDD** | SATA | Slowest, mechanical |
| **SATA SSD** | SATA | Faster, no moving parts |
| **NVMe SSD** | PCIe (M.2) | Fastest |

**Check the interface first.** A SATA solid-state drive and a PCIe NVMe drive both fit some M.2 sockets. Other sockets support only one interface. A Serial Attached SCSI (SAS) drive requires a compatible controller and connection. Drive shape alone settles neither compatibility nor throughput.

A **2.5-inch drive** needs a bay with the right height and connector location. To fit a smaller drive into a 3.5-inch desktop bay, check the mounting bracket and backplane alignment. A 2.5-inch SAS drive still needs a compatible SAS controller.

For **removable media**, choose a USB flash drive for an approved file handoff or a compatible memory card for a camera. Check the reader's card format and capacity support. An optical drive needs explicit support for the disc format. A DVD reader alone offers no assurance of Blu-ray playback.

**RAID** combines drives for speed or redundancy:

| Level | Behavior | Minimum drives |
|-------|----------|----------------|
| **RAID 0** | Striping, speed, no redundancy | 2 |
| **RAID 1** | Mirroring, full redundancy | 2 |
| **RAID 5** | Striping with parity | 3 |
| **RAID 6** | Double parity | 4 |
| **RAID 10** | Mirror plus stripe | 4 |

**Failure limits.** RAID 0 loses the array if one member fails. A two-drive RAID 1 mirror or a RAID 5 set tolerates one failed member. RAID 6 tolerates two. In RAID 10 with two-drive mirrors, losing both members of one pair breaks the array even if another pair stays healthy.

*RAID is not a backup. It protects against drive failure, not against deletion or ransomware.*

## Motherboards, CPUs, and Add-on Cards

You install the core components and configure firmware.

**Form factors** set board size: **ATX** is full-size, **microATX** is smaller, and **Mini-ITX** is the smallest. **CPU architecture** spans **x86/x64** for desktops and servers and **ARM** for phones, tablets, and modern laptops.

You set firmware in **BIOS/UEFI**: boot order, virtualization support, **Secure Boot**, and a **TPM** for encryption keys. UEFI supports modern boot features, including Secure Boot, but does not require a graphical interface or mouse. Booting from a volume larger than 2 TB also depends on partition layout, firmware, operating system, and device support.

```text
Common UEFI settings to know:
- Boot order / boot priority
- Secure Boot (on/off)
- TPM / fTPM enable
- Intel VT-x / AMD-V virtualization
- XMP/EXPO memory profile
```

### Check the board manual (3.3–3.5)

A desktop needs a second memory module and an M.2 drive. Check the **memory channel diagram** for the paired slots and verify processor and board support for ECC. Slot colors and the desktop label alone settle neither question. Match the drive's length and SATA or PCIe interface to the socket. Check whether using the socket disables a SATA port.

**CPU compatibility** depends on the exact Intel or AMD processor, socket, chipset and supported firmware version. A multicore processor contains several processing cores in one package. A multisocket board accepts separate processors. Confirm cooler clearance before ordering either part.

Before installing a **motherboard**, compare the chassis mounting points with the board diagram. With power isolated and static protection in place, fit standoffs only at matching holes. An extra metal standoff underneath the board risks a short circuit.

For the **CPU**, follow the socket guide. Align the orientation marks and lower the processor into place without forcing the contacts. Secure the retention mechanism, install the cooler and connect the fan to the specified header. After assembly, verify the reported processor model, memory capacity and temperature in firmware.

Use the cooler maker's specified **thermal paste or pads**. Keep the specified pad thickness where parts have a gap. A liquid cooler adds a pump and radiator to the heat path. Check pump and fan operation after installation and stop if temperatures climb abnormally.

For a **virtualization** workstation, confirm processor support and check the firmware setting for Intel VT-x or AMD-V. After an approved change, verify the host reports hardware virtualization available. A successful operating system boot alone does not test this feature.

A **firmware setup password** limits settings changes. A **boot password** prompts at startup. Review USB permissions separately from boot order when a keyboard works but a USB recovery drive fails to appear as a boot option.

### Install an expansion card (3.5)

A workstation needs to record a camera feed. A **capture card** receives video from an external source. A **video card** drives a display. A sound card adds audio inputs or outputs, while a network interface card adds a network connection.

1. **Check the slot.** Legacy PCI and PCI Express (PCIe) use different connectors. For a PCIe capture card, verify physical fit and available electrical lanes with other slots occupied. Check clearance and any auxiliary power requirement.
2. **Isolate power.** Follow the service guide, disconnect power and use electrostatic discharge protection. Seat and secure the card as directed. Match internal cables to the documented header pinout. A front USB header and a front panel switch header serve different circuits.
3. **Verify the input.** After reassembly, confirm device detection and install the approved driver. Record and play back a short test pattern. If the card appears but the preview stays blank, verify the source format and selected input.

**Firmware controls** serve different purposes. Secure Boot checks signatures against firmware trust rules before starting boot software. A Trusted Platform Module (TPM) protects keys and supports release based on measured system state. A hardware security module (HSM) often serves key operations for multiple applications. *Verify the recovery process before any change affecting encrypted storage.*

## Power Supplies

You size the **power supply unit (PSU)** to the system load with headroom. You match input voltage (110V/230V), wattage, and connector types (24-pin ATX, 8-pin CPU, PCIe for GPUs). *An undersized PSU causes random shutdowns under load.*

### Select a replacement supply (3.6)

Check the **AC input range** against the local 110–120 VAC or 220–240 VAC supply. With power disconnected, match the **20+4 pin** main connector to the board. The detachable four pins belong to the main plug. CPU power uses a separate connector. Use only cables approved for the exact modular supply.

**Efficiency** compares DC output with AC input. At 90% efficiency, 360 W of output draws 400 W from the wall. A redundant pair designed for failover needs enough capacity to carry the required load after one supply fails.

Read the **DC output limits** separately. A 12 V rail rated for 30 A supplies up to 360 W on the rail. Check combined limits for the 3.3 V and 5 V outputs on the label. Adding each rail's individual maximum often exceeds the supply's combined rating.

A **modular supply** lets you detach unused leads. Verify the chassis fit, mounting holes, board pinout and cable set before installation. Disconnect mains power and keep the supply enclosure sealed. After reassembly, verify startup and stable operation under the intended load.

## Printers

You deploy and maintain multiple printer types.

| Type | How it prints | Maintenance |
|------|---------------|-------------|
| **Laser** | Toner fused by heat | Replace toner, maintenance kit |
| **Inkjet** | Sprayed liquid ink | Clean heads, replace cartridges |
| **Thermal** | Heat on special paper | Replace paper, clean heating element |
| **Impact** | Pins strike a ribbon | Replace ribbon, used for carbon copies |

For an **impact printer** with faint multipart copies, check the paper thickness setting and fit the specified ribbon and forms. If the same dots stay missing on a self-test, consult the service guide for printhead replacement. Let the head cool and respect the limits on user-serviceable parts.

The **laser imaging process** has seven steps: processing, charging, exposing, developing, transferring, fusing, and cleaning. You configure drivers, network connectivity, and secure features like **PIN-released printing**.

## Additional Hardware Objective Details

For displays, compare pixel density, resolution, refresh rate, and color gamut. A higher refresh rate improves motion smoothness when the panel and graphics path support it. Color gamut describes the range of colors a display reproduces. Touch digitizers detect input, while the panel produces the image.

Display types also include Mini-LED. Cable recognition includes USB 2.0 and USB 3.0, Thunderbolt, serial, HDMI, DisplayPort, DVI, VGA, SATA and eSATA. Check connector shape and supported signal before choosing an adapter. Motherboard power and expansion connections include PCI, PCIe, SATA, eSATA, headers, M.2, and the correct CPU and board power plugs. Add-on cards include sound, video, capture, and network cards.

Power-supply checks include input voltage, 3.3 V, 5 V, and 12 V output rails, wattage, energy-efficiency rating, modular connectors, and redundant units in systems designed to use them. Compare the label with the device requirements and regional power source before installation.

For copper cabling, recognize T568A and T568B pinouts and use the same standard at both ends for a straight-through cable. Plenum-rated cable suits air-handling spaces where local code requires it. Direct-burial coax is rated for underground exposure. Identify DB9 serial, F-type coax, ST fiber, RJ11, RJ45, and punchdown terminations by use.

Storage comparisons also include SAS interfaces, removable flash and memory-card media, and optical drives. Board compatibility includes CPU socket and chipset support, multisocket systems, PCI and PCIe slots, M.2, headers, and power connectors. A hardware security module protects cryptographic keys in a dedicated boundary. Check the motherboard manual before installing a card or enabling a firmware option.

When configuring a multifunction printer, match the supported driver and connection, then verify duplex, orientation, tray, and quality settings. Restrict shared printing with authentication or badge release where available, review audit logs, and test scans to email, SMB, and cloud destinations. Match maintenance to the print mechanism, such as cleaning an inkjet printhead or replacing a laser maintenance kit.

## Check a workstation upgrade (objectives 3.2, 3.4 and 3.5)

- **Cabling.** Both unshielded twisted pair (UTP) and shielded twisted pair (STP) use twists to reduce interference. Near noisy machinery, a shielded installation also needs compatible terminations and proper bonding. Inside the case, a legacy four-pin Molex peripheral connector supplies power. A drive still needs a separate data connection.
- **Storage.** A 3.5-inch hard disk needs a suitable bay. A 7,200 RPM spindle completes a rotation in about 8.3 ms, compared with 11.1 ms at 5,400 RPM. Those figures describe rotation time alone. An mSATA solid-state drive has no spindle and requires a slot wired for mSATA. A similar-looking Mini PCIe slot alone does not establish compatibility.
- **Cooling.** A heat sink draws heat away from the processor. A fan moves air across the fins. If temperatures rise after service, power down and disconnect power before checking the mounting pressure, thermal interface and fan connection. After reassembly, compare the firmware fan settings, reported speed and CPU temperature. Shut down if the temperature climbs toward the processor limit.

## Commission a shared printer (3.7–3.8)

1. **Prepare the site.** Allow ventilation and tray clearance. Remove shipping locks and packing as directed before powering on.
2. **Choose the connection.** USB suits one workstation. Ethernet or approved wireless access suits a network printer. Check firmware and driver compatibility before publishing a queue through a print server.
3. **Test release.** Submit a two-page fictional document for duplex printing. Verify the device holds the job until badge authentication, prints on both sides from the selected tray and records the release.
4. **Test scanning.** Scan a harmless page to the approved destination. Confirm the intended user receives a readable file. Stop if the file appears in an unintended share.

**Firmware check.** Compare the printer's reported revision and model with the manufacturer's release notes. Before an approved update, preserve configuration settings and arrange a maintenance window with stable power. After restart, verify the revision, print a test page and repeat the scan and release checks.

### Verify the queue and scan destination (3.7)

A **printer share** gives authorized clients a named queue. The print server manages jobs for the queue. Select a driver matching the client operating system, printer and supported page description language. If a logo prints incorrectly through one driver, compare a sample page using another supported driver with the same orientation, paper size and quality.

| Scan destination | Confirmation |
|---|---|
| **Email** | Check the recipient and open the sample attachment |
| **SMB share** | Verify the scanner writes to the approved folder and the recipient has read access |
| **Cloud service** | Verify the account, target folder and sharing permissions before scanning real records |

*Use the flatbed for a fragile original. Use the feeder for a stack of suitable loose sheets.*

### Maintain the paper path (3.8)

For an **inkjet jam**, follow the model's shutdown and clearance procedure. Remove scraps from the accessible paper path and inspect rollers and guides. After replacing a cartridge, run the prescribed alignment or calibration and compare a fresh nozzle check. An incomplete pattern calls for the approved head-cleaning cycle.

| Device | Maintenance decision |
|---|---|
| **Laser** | Let hot components cool as directed before replacing a kit. Run the prescribed cleaning and calibration cycle |
| **Inkjet** | Check a nozzle pattern for missing lines. Inspect feed rollers for pickup problems |
| **Direct thermal** | Check heat-sensitive paper orientation and remove debris from the feed assembly according to the manual |
| **Impact** | Check multipart paper alignment and ribbon condition before considering printhead replacement |

*Repeat the same sample job after service to verify the original fault cleared.*

## Next Steps

Continue Core 1 with [Virtualization and Cloud Computing](/a-plus/virtualization-cloud-computing-concepts/) and diagnose failures in [Hardware and Network Troubleshooting](/a-plus/hardware-network-troubleshooting-core1/). Review [Networking Fundamentals](/a-plus/networking-fundamentals-tcp-ip-wireless-protocols/) for cabling context. Return to the [CompTIA A+ Course](/a-plus-start/) and review [tips for passing CompTIA exams](/articles/tips-and-tricks-for-passing-comptia-exams/).
