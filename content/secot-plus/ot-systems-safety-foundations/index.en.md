---
title: "CompTIA SecOT+ (SOT-001): OT Systems and Safety Foundations"
date: 2025-01-01
lastmod: 2026-12-31
toc: true
draft: false
description: "Study SecOT+ SOT-001 safety, OT devices and protocols. Compare controller commands with sensor feedback."
genre: ["CompTIA SecOT+ Course", "OT Systems", "Safety Foundations", "Industrial Control Systems", "SCADA", "PLC", "Industrial Protocols", "Operational Technology", "SOT-001", "Cybersecurity"]
tags: ["CompTIA SecOT+", "SOT-001", "lockout tagout", "job safety analysis", "PLC", "HMI", "SCADA", "DCS", "safety instrumented system", "historian", "ladder logic", "Modbus", "DNP3", "Profibus", "OPC UA", "IT/OT convergence", "remote terminal unit"]
cover: "/img/cover/comptia-secot-ot-systems-safety-foundations.webp"
coverAlt: "An illustration of a control room with a large human-machine interface displaying data. Surrounding elements represent sensors, actuators, and PLCs, all set against a dark background with vibrant colors."
coverCaption: "Build a Safety-First Foundation in OT Systems"
---

**CompTIA launched SecOT+ SOT-001 on December 8, 2026.** This lesson follows domain 1 of the published version 2.1 exam objectives.

Use the [CompTIA SecOT+ page](https://www.comptia.org/en-us/certifications/secot/) for current exam details. The exercises help you practice OT decisions. They do not establish exam readiness.


[Click Here to Return To the CompTIA SecOT+ Course Page](/secot-plus-start/)

**OT Systems and Safety Foundations** accounts for **14%** of the SecOT+ (SOT-001) exam. This domain establishes the language and safety mindset you need before you secure anything. In operational technology, a mistake can injure people or shut down critical infrastructure, so safety always comes before security. *Learn the components, the systems, the control logic, and the protocols cold, because every later domain builds on this vocabulary.*

**Operational technology (OT)** is hardware and software that monitors and controls physical processes, devices, and infrastructure. OT differs from IT in one fundamental way. IT protects data, while OT protects a physical process. Availability and safety outrank confidentiality, and a single device may run for twenty years without a reboot.

## Safety First

You never touch OT equipment without controlling its hazards first. A control change that looks trivial on a screen can move a real valve or motor, so you plan for the physical result every time.

| Practice | Purpose |
|----------|---------|
| **Lockout/tagout (LOTO)** | De-energizes and locks equipment with a physical lock and a warning tag so it cannot start during maintenance |
| **Job safety analysis (JSA)** | Breaks a task into steps to identify and control hazards before work begins |
| **Personal protective equipment (PPE)** | Protects workers with helmets, gloves, goggles, hearing protection, and similar gear |
| **Safety briefing** | Reviews hazards and controls in a meeting before work starts |
| **Safety outbrief** | Reviews what happened and any safety issues in a meeting after work ends |

*Safety is not a checkbox. It is the first thing the exam expects you to consider before any maintenance or security task.*

You must also recognize the **hazards** present in industrial spaces and the **industrial ratings** that tell you whether a device or tool is safe to use in a given area.

- **Electrical** hazards include shock, arc flash, and electrocution from energized conductors.
- **Pressure** hazards come from compressed gas, steam, and hydraulic systems that can rupture.
- **Heights** introduce fall hazards on towers, tanks, and elevated platforms.
- **Temperature** hazards include burns from hot surfaces and frostbite from cryogenic lines.
- **Fire** and explosion hazards exist where fuel, dust, or vapor can ignite.
- **Chemical** hazards include corrosive, toxic, and reactive substances.
- **Water** hazards include drowning, slips, and electrical danger near wet areas.

*Industrial ratings such as hazardous-area and ingress-protection markings tell you if equipment can operate safely in an explosive, wet, or dusty zone. Never bring an unrated device into a rated area.*

### Decide whether work should start (1.1)

A **maintenance crew** arrives to inspect a pump in a wet area. The enclosure carries a water ingress rating. The job safety analysis also identifies flammable vapor. Does the rating cover both hazards?

**Hold the work.** A water rating says nothing about ignition protection. Ask the site safety lead to verify the area classification and equipment approvals. Review injury or loss of life from ignition, property damage from fire and environmental harm from a spill during the safety meeting.

**Energy isolation** needs separate verification. Authorized staff follow the site procedure for isolation, locks and tags, stored energy and verification before work. A stopped motor or a lock alone gives no assurance about trapped pressure. Record the mismatch and corrective action at the outbrief.

**What if pressure builds back up (1.1)?** A tag warns workers. A lock restrains an energy-isolating device. Where OSHA's hazardous energy standard applies, authorized staff verify isolation before service. If hazardous energy might accumulate again, continue verification until servicing ends or the risk passes. [OSHA 29 CFR 1910.147](https://www.osha.gov/laws-regs/regulations/standardnumber/1910/1910.147)

## OT Components and Field Devices

These are the building blocks of any control system. The exam expects you to identify each one by what it does.

- A **sensor** measures a physical property such as temperature, pressure, or flow and reports it to the control system.
- An **actuator** converts a control signal into physical motion or action, such as opening a valve.
- A **controller** processes inputs and issues commands to actuators.
- A **programmable logic controller (PLC)** is a ruggedized industrial computer that automates machinery and processes.
- A **human-machine interface (HMI)** lets operators monitor and control a process from a screen.
- A **variable frequency drive (VFD)** controls motor speed by varying the frequency of the supplied power.
- A **relay** is an electrically operated switch that opens or closes a circuit.
- An **intelligent electronic device (IED)** is a microprocessor controller used in power systems for protection and control.
- A **remote terminal unit (RTU)** collects field data and relays it to a SCADA system over distance.
- An **engineering workstation** configures, programs, and maintains control system devices.
- An **operator workstation** is the station an operator uses to run and watch the process.
- A **historian** records time-series process data for trending and analysis.
- A **transient or portable device** is a laptop, tablet, or USB tool that connects to OT only temporarily and is a common infection path.

**Read a valve record (1.2).** In a training record, the PLC sends an open command to a valve actuator at 09:00. The HMI shows the command. The historian’s last position sensor sample reads closed at 08:59. Did the valve open?

**Position unknown.** The display confirms the command and the historian preserves an earlier reading. Neither confirms movement. Ask for a valid position sample from after the command. A later open reading would support the reported position at the sample time. Keep the actual opening time unresolved.

## Industrial Control Systems

Components combine into larger **industrial control systems (ICS)** that run a plant, a utility, or a pipeline.

| System | Role |
|--------|------|
| **SCADA** | Supervisory control and data acquisition that monitors and controls geographically distributed assets |
| **Distributed control system (DCS)** | Spreads controllers across a plant to run continuous processes locally |
| **Localized control network** | A control network confined to a single area, line, or machine |
| **Safety instrumented system (SIS)** | Brings a process to a safe state when limits are exceeded |
| **Manufacturing execution system (MES)** | Tracks and manages production on the plant floor and bridges to business systems |
| **Stand-alone system** | A control system that runs in isolation without network connectivity |

*A safety instrumented system performs defined safety functions. The required separation and independence follow the hazard analysis and safety integrity level. Integrated platforms need validated logical and physical separation. Do not assume independence from a diagram alone.*

OT secures the systems that run **critical infrastructure**. These sectors include energy, water and wastewater, oil and gas, manufacturing, transportation, chemical, and food and agriculture. A failure in any of them can affect public safety and national security, which is why the exam ties OT security to consequences beyond a single company.

The **IT and OT roles** differ in what they protect and how they prioritize. The table below frames the contrast the exam tests.

| Dimension | IT | OT |
|-----------|----|----|
| **Top priority** | Confidentiality of data | Safety and availability of the process |
| **Uptime** | Reboots and patches are routine | Systems run for years and rarely stop |
| **Lifespan** | Three to five years | Fifteen to thirty years |
| **Patching** | Frequent and scheduled | Rare, tested, and often deferred |

**Stand-alone networks** still connect local equipment. A packaging line with several controllers and one operator station might have no upstream link. Include the engineering laptop and removable media in the maintenance plan even when the line runs independently.

## Control Logic and Programming

PLCs run logic you must recognize on sight. The exam names four IEC 61131-3 languages plus the runtime values a controller tracks.

- **Ladder logic** is a graphical language that resembles relay control diagrams and reads like rungs on a ladder.
- A **function block diagram** connects reusable function blocks with signal lines.
- **Structured text** is a high-level textual language similar to Pascal.
- A **sequential function chart** breaks a process into ordered steps and transitions.

The runtime values below are what the logic reads and writes while the process runs.

| Term | Meaning |
|------|---------|
| **Process variable** | The measured value the controller tries to regulate |
| **Set point** | The target value the controller works to maintain |
| **Current value** | The live reading of a process variable right now |
| **Input/output (I/O)** | The wired or networked points that read sensors and drive actuators |
| **Tag** | A named reference to a memory location or data point in the controller |
| **Timer** | A logic element that counts time to delay or sequence an action |
| **Watchdog** | A timer that resets or alarms a system that stops responding |

### Read a control record (1.3)

A training display shows a **temperature tag** at 18 °C against a 20 °C set point. The gap is 2 °C. The input supplies the measurement. Check the recorded output and equipment feedback separately before concluding the heater ran.

**Control logic** takes several forms. A functional block diagram shows connected inputs and outputs. A structured text listing expresses conditions and assignments in statements. Sequential function blocks organize steps such as fill, mix and inspect. A chart shows the transition between steps.

**Timing checks** answer different questions. A timer tracks elapsed mixing time, while a watchdog checks whether the controller still completes its work. A healthy watchdog gives no assurance about sensor accuracy.

## OT Protocols

OT protocols were built for reliability and real-time behavior, not security. Most carry no authentication or encryption by default, so any device that can reach them is trusted. The exam groups protocols by their transport.

**Serial protocols** run over older point-to-point and multidrop wiring.

| Serial Protocol | Use |
|-----------------|-----|
| **RS-232 / RS-485** | Physical serial standards for point-to-point and multidrop links |
| **Modbus RTU** | Simple serial protocol for polling industrial devices |
| **Profibus** | Fieldbus connecting controllers and field devices |
| **Data Highway Plus** | Legacy Allen-Bradley peer-to-peer control network |
| **DNP3** | SCADA communications common in electric and water utilities |

**Serial link example**. An equipment drawing shows one RS-232 connection between two devices and an RS-485 segment shared by several instruments. The wiring alone leaves the message format unknown. A PROFIBUS DP label points to cyclic exchange between controllers and distributed field devices. Data Highway Plus instead connects peer stations on a legacy control network.

**Ethernet protocols** carry control traffic over industrial Ethernet.

| Ethernet Protocol | Use |
|-------------------|-----|
| **Modbus TCP** | Modbus framed over Ethernet |
| **EtherNet/IP (CIP)** | Common Industrial Protocol over Ethernet, common in factories |
| **EtherCAT** | Real-time Ethernet fieldbus for fast motion control |
| **Profinet** | Industrial Ethernet for automation |
| **OPC DA / OPC UA** | Cross-platform industrial data exchange, with OPC UA adding security |
| **BACnet / KNX** | Building automation and control networks |

**Read the application notes.** Modbus TCP carries Modbus messages over TCP/IP. PROFINET connects controllers to distributed inputs and outputs on industrial Ethernet. For a building, BACnet defines objects and services for exchanging equipment data. KNX links building devices such as switches, occupancy sensors and lighting actuators. Both building systems support multiple media, so check the installation record before assuming Ethernet.

**Wireless protocols** connect remote, mobile, or hard-to-wire assets.

| Wireless Protocol | Use |
|-------------------|-----|
| **VHF** | Very high frequency radio for voice and telemetry over distance |
| **AIS** | Automatic identification system for vessel tracking |
| **VSAT** | Very small aperture terminal satellite links for remote sites |
| **M-Bus** | Meter-bus for reading utility meters |
| **802.15.4** | Low-rate wireless for sensor networks such as Zigbee |
| **802.11** | Wi-Fi for plant and field connectivity |

**Coverage decision**. A field tablet uses 802.11 for local access. Check coverage and interference along the worker’s route. A remote station might use VSAT for a satellite connection beyond the local network. Check delay and loss of service against reporting deadlines before depending on the link.

*OPC UA is the outlier because it was designed with security in mind. Legacy protocols like Modbus and DNP3 trust any device that can reach them, which is why segmentation matters so much in OT.*

**Transport check (1.4)**. Wireless M-Bus uses radio. The wired M-Bus variant uses a cable. DNP3 also appears on IP networks. Confirm the medium and protocol variant from the equipment record before choosing a monitoring point.

## Legacy and Modern Infrastructure

OT environments mix decades-old gear with new cloud-connected platforms, and the exam asks you to compare the two. **Legacy infrastructure** is purpose-built and hard to change, while **modern infrastructure** is virtualized, software-defined, and often cloud-connected.

| Aspect | Legacy Infrastructure | Modern Infrastructure |
|--------|-----------------------|------------------------|
| **Operating system** | Embedded, custom, or real-time operating system (RTOS) | Commodity operating systems on virtual machines and containers |
| **Hardware** | Fixed-function, single-purpose controllers | General-purpose servers and edge compute |
| **Protocols** | Proprietary serial fieldbus with no security | Routable, sometimes encrypted protocols |
| **Physical ports** | Exposed serial and parallel ports | Managed USB and network ports |
| **Applications** | Vendor-locked, rarely updated | Modular, frequently updated software |

**Physical port review**. A legacy serial connector might still support essential maintenance. Confirm its purpose with the equipment owner and protect access to the cabinet. For a managed USB port, document permitted media and approved exceptions.

Modern OT borrows heavily from IT. You should know these building blocks.

- **Virtualization** runs control software on **virtual machines** managed by a **hypervisor**, with **virtual switching**, **virtual PLCs**, and **containers** replacing some physical hardware.
- **Software-defined networking (SDN)** controls network behavior in software instead of fixed hardware configuration.
- **Middleware** connects applications and systems that were never designed to talk to each other.
- **AI, ML, and generative AI** capabilities now assist with anomaly detection, optimization, and operator support.
- **Cloud** models include **public**, **private**, **hybrid**, **edge**, and **vendor-managed** deployments that extend OT beyond the plant.
- A **privatized backbone** is a dedicated private network that carries critical traffic instead of the public internet.
- **Autonomous systems** make and act on decisions with little or no human input.

*Modern features add efficiency and visibility, but every new connection is a new path for an attacker. Map the convergence before you trust it.*

### Compare deployment choices (1.5)

**Support status** depends on the supplier and release. A legacy workstation might run an unsupported general-purpose operating system. A new embedded controller might run a supported proprietary real-time operating system. Check the support agreement for hardware, applications and drivers separately.

**Operating system choice** affects support. A supplier often controls driver updates for a custom image. A commodity operating system supports many applications, but the equipment supplier still needs to confirm compatibility with the control software. Record both support timelines.

| Design choice | What to check before approval |
|---|---|
| **Virtual PLC** | A hypervisor schedules virtual machines. Check timing under shared load and trace virtual switching between guests. Containers share a host kernel, so include host upkeep in the plan. |
| **Cloud infrastructure** | Public services use provider infrastructure. A private cloud serves one organization. Hybrid designs link distinct environments. Identify which data and functions cross the boundary. |
| **Edge devices** | Local processing reduces dependence on a remote service. Check which functions survive a link outage and who recovers vendor-provided services. |
| **Machine learning and generative AI** | A model might flag atypical vibration. A text generator might draft a maintenance summary. Check the reading against source data and require human review before action. |

*Ask which local functions still meet their deadlines during a network outage.*

**Virtual switching** moves traffic between virtual interfaces, sometimes entirely inside one server. Check whether monitoring covers this path. A virtual PLC runs control logic as software on a supported computing platform. Record the platform dependencies alongside the controller configuration.

**Vendor service example**. A supplier hosts condition monitoring for a motor. During a service outage, local protection must still meet the approved design. Assign responsibility for local checks, restoration of the feed and review of missing samples.

## IT/OT Convergence

**IT/OT convergence** integrates information technology and operational technology networks and practices. It brings efficiency and remote visibility, but it also exposes fragile OT devices to IT-borne threats. Many OT devices run a **real-time operating system** for predictable timing or an **embedded operating system** with fixed functions, and they often cannot be patched on an IT schedule. That gap between IT expectations and OT reality is the tension you will manage for the rest of this course.

## Final SOT-001 objective expansion: hazards and sectors

Hazard identification starts before work on an OT asset. Review the job safety analysis, process hazards, energy sources, and site-specific safety procedures with the responsible operator. Lockout/tagout and PPE follow the site's approved process. Never infer that a simulator or an isolated cyber range represents a safe state in a live process. The final objective summary also expects recognition of critical infrastructure sectors and a broader protocol set, including BACnet alongside Modbus, DNP3, and Profinet. Identify each protocol by its deployment context and transport rather than assuming one protocol describes every layer.

Use the [final CompTIA SecOT+ objectives](https://www.comptia.org/en-us/certifications/secot/) as the current checklist.

## Disambiguate AIS and OPC generations, then verify protocol security (1.4)

In OT documentation, AIS may mean Automated Information System or, in maritime navigation, Automatic Identification System. Expand the acronym at first use and name the system so the two meanings do not get confused.

**Exam terminology**. SOT-001 uses Automated Information System for a system which collects, processes or distributes information automatically. The name alone identifies no specific radio protocol. A reference to vessel identification over VHF points to the maritime meaning.

Classic OPC Data Access (DA) commonly uses Microsoft COM/DCOM. OPC Unified Architecture (UA) uses a platform-independent architecture and supports its own security mechanisms. Do not group OPC DA and UA as though they share identical platform and transport properties.

Modbus and DNP3 deployments vary. Legacy Modbus/TCP often lacks built-in authentication, while Modbus Security adds TLS and certificate-based authentication. DNP3 Secure Authentication adds authentication mechanisms to supported deployments. Verify the protocol variant, device capability, configuration, and actual security settings before making a blanket claim about protection.

## Verify the safety observation for the current stage (1.1) {#verify-the-current-safety-observation}

In the [recovery tabletop](/secot-plus-start/#return-to-service-tabletop), a fictional training-cell display stops updating at 09:00 UTC. At 09:12, an authorized local observer records the exercise hold condition. At 09:21, the display is available again. The recovery packet has no new local safety observation by the 09:25 review.

**Decision.** Keep the return-to-service decision open. The 09:12 observation describes an earlier stage of the exercise. Ask the designated operations and safety representatives to verify current conditions under the approved exercise plan. Record their observation time, role, and result. Treat this as a tabletop decision using the supplied records.

## Next Steps

With the foundations set, continue to [OT Risk Management](/secot-plus/ot-risk-management/) to learn how to assess and treat risk in these environments. Return anytime to the [CompTIA SecOT+ Course](/secot-plus-start/).
