---
title: "CompTIA A+ (220-1201): Virtualization and Cloud Computing"
date: 2025-01-01
lastmod: 2026-10-21
weight: 4
toc: true
draft: false
description: "Master virtualization and cloud computing for the CompTIA A+ 220-1201 Core 1 exam. Learn virtual machines, hypervisors, VDI, containers, cloud models, and cloud characteristics."
genre: ["CompTIA A+ Course", "Virtualization", "Cloud Computing", "Hypervisors", "IT Support", "CompTIA Certification", "Help Desk", "Containers", "VDI", "IT Fundamentals"]
tags: ["CompTIA A+", "220-1201", "virtualization", "cloud computing", "hypervisor", "VDI", "containers", "IaaS", "SaaS", "PaaS", "private cloud", "public cloud", "hybrid cloud", "elasticity"]
cover: "/img/cover/comptia-a-plus-virtualization-cloud-computing.webp"
coverAlt: "An abstract digital illustration showing interconnected virtual machines and hypervisors, layered representations of various cloud models, all against a dark background with vibrant blue and green accents."
coverCaption: "Master Virtualization and Cloud Computing for the A+ 220-1201 Exam"
---

[Click Here to Return To the CompTIA A+ Course Page](/a-plus-start/)

**Virtualization and Cloud Computing** is **11%** of the **CompTIA A+ 220-1201 Core 1** exam. This module covers virtual machines, hypervisor types, VDI, containers, cloud models, and cloud characteristics. *This is the smallest Core 1 domain, but the concepts appear across modern IT support.*

Virtualization runs many systems on one machine. Cloud computing rents that capacity from a provider so you pay only for what you use. Together they power most of the infrastructure you support today. This module gives you the vocabulary and the models.

## Virtualization Concepts

You run software-defined computers on physical hardware.

- A **virtual machine (VM)** emulates a full computer with its own OS, isolated from the host.
- A **sandbox** restricts untrusted code and reduces host exposure. Escapes, shared folders, network access, and management mistakes remain possible.
- **Test and development environments** let you try changes without risking production.
- **Snapshots** capture a VM state so you roll back after a failed change.

*Virtualization saves money by packing many workloads onto fewer physical servers.*

## Hypervisor Types

You pick the hypervisor that fits the workload.

| Type | Runs on | Example | Use |
|------|---------|---------|-----|
| **Type 1 (bare metal)** | Directly on hardware | ESXi, Hyper-V, Proxmox VE | Data centers, servers |
| **Type 2 (hosted)** | On top of an OS | VirtualBox, VMware Workstation | Desktops, labs, testing |

**Type 1** hypervisors run directly on host hardware, while **Type 2** products run through a host OS. Security and speed depend on the product, workload, patch level, and configuration. Neither type guarantees guest isolation.

## Virtualization Requirements

You meet the prerequisites before a VM runs well.

- **CPU support** for **Intel VT-x** or **AMD-V**, enabled in UEFI.
- Enough **RAM** to allocate to each guest plus the host.
- **Storage** for virtual disks, ideally on fast SSDs.
- **Network** configuration with bridged, NAT, or host-only adapters.
- **Security** isolation controls to reduce guest-to-host risk. Account for VM escapes, shared resources, network paths, and management mistakes.

### Plan a test environment (4.1)

A developer needs two VMs to exchange sample records without reaching the office network. Choose an **isolated virtual network** with only the two guests attached. A bridged adapter joins the external network. Network address translation (NAT) usually permits outbound traffic. A host-only network generally includes the host.

**Practice check.** A host has 80 GB free. Each guest needs 30 GB and you budget an additional 15 GB per guest for one snapshot. The 90 GB plan exceeds available storage by 10 GB even before host overhead. Provide more space or reduce the test scope. *Verify the network attachments, shared folders and free space before starting both guests.*

## Desktop Virtualization and Containers

You deliver desktops and apps without local installs.

- **Virtual Desktop Infrastructure (VDI)** hosts user desktops on a central server, streamed to thin clients.
- **Containers** package an app with its dependencies but share the host OS kernel, so they are lighter than VMs.

Containers start in seconds and use less memory than full VMs. To understand the trade-offs, read [Docker vs VMs](/articles/docker-vs-vms/).

### Run a legacy application (4.1)

A records clerk needs a viewer built for an older operating system. **Application virtualization** packages or delivers the program separately from a conventional install. A local package still needs compatible operating system features. If the viewer needs an older kernel, consider a **virtual machine** with an approved guest OS and restricted access.

For **cross-platform virtualization**, check both the operating system and the processor instruction set. A host running one OS and a guest running another on the same processor architecture often support hardware virtualization. An x86-only guest on an ARM host needs compatible emulation or a different host.

**Practice check.** The clerk uses an ARM tablet. The organization already operates an approved x86 virtual desktop with the viewer. Choose **VDI** and test a sample record in the remote session. Verify the file stays in approved storage. If policy excludes the legacy viewer, seek a supported conversion tool.

## Cloud Computing Models

You choose a deployment model by who owns and uses the resources.

| Model | Who uses it |
|-------|-------------|
| **Public** | Shared infrastructure from a provider like AWS or Azure |
| **Private** | Dedicated infrastructure for one organization |
| **Hybrid** | A mix of public and private |
| **Community** | Shared by organizations with common needs |

A **community cloud** serves a defined group, such as universities with common research requirements. A university using a public provider's dedicated server still needs to check who controls and shares the surrounding cloud environment. Renting one dedicated machine alone does not establish a private cloud.

A **hybrid cloud** connects distinct cloud environments so workloads or data move between them. For example, a university keeps records in a private cloud and transfers approved, de-identified datasets to public cloud capacity for analysis.

## Cloud Service Models

You match the service model to how much you want to manage.

**Read the second SaaS row as the complete allocation of duties.** The short entry omits customer responsibilities for accounts, devices and sharing.

| Model | You manage | Provider manages |
|-------|------------|------------------|
| **IaaS** | OS, apps, data | Hardware, network, virtualization |
| **PaaS** | Apps and data | OS, runtime, infrastructure |
| **SaaS** | Just your data | Everything else |
| **SaaS** | Identities, access, sharing, endpoints, data, and service configuration | Application platform and underlying service infrastructure, per contract |

**IaaS** gives the most control, **SaaS** gives the least responsibility. Compare the major providers in [AWS vs Azure vs Google Cloud Platform](/articles/aws-vs-azure-vs-google-cloud-platform/).

## Cloud Characteristics

You recognize the traits that define cloud services.

- **Shared vs dedicated resources** trade cost for isolation.
- **Metered utilization** charges by actual usage.
- **Rapid elasticity** scales capacity up or down on demand.
- **High availability** keeps services running through failures.
- **Multitenancy** lets many customers share infrastructure securely.

*Elasticity is what lets a website handle a traffic spike without buying permanent hardware.*

**Availability** depends on the failure you plan for. Two application instances on one host handle extra traffic but both stop if the host fails. Place replicas on independent hosts, account for shared database dependencies and test failover. A provider's availability target describes a service commitment. Recovery of a deleted file requires a separate plan.

## Additional Virtualization Objective Details

A VM's requirements include CPU virtualization support, memory, storage capacity and performance, networking, and security boundaries. Application virtualization can isolate or deliver an application without a conventional local install. Snapshots support short-term rollback but do not replace independent backups.

Cloud services also differ by resource sharing and control. A **dedicated** resource is reserved for one customer, while a **shared** resource serves multiple tenants with logical isolation. **Metered utilization** measures consumption for billing. **Elasticity** adjusts capacity as demand changes. Check ingress and egress charges, availability commitments, data location, and access controls when comparing service offers.

## Expand the customer side of the SaaS boundary (objective 4.2)

SaaS reduces the customer's responsibility for maintaining the application platform, but the customer still manages identities, access, sharing, endpoint security, data classification, retention, and recovery choices. The provider operates the service and underlying platform under its contract. Map the exact task to the provider/customer responsibility matrix instead of using a blanket "customer data only" rule.

File synchronization can propagate accidental or malicious deletion to other synchronized devices. Version history and sync are useful recovery aids, but they are not automatically an independent backup. Test restore from a separate protected copy.

### Estimate transfer charges (4.2)

An office uploads a 2 GB training file once. Six branches each download one complete copy. From the provider's perspective, **ingress** totals 2 GB and **egress** totals 12 GB. At an illustrative rate of $0.05 per GB outbound with free inbound transfers, the transfer charge is $0.60 before storage or request fees.

*Use the contract's billing units and allowances.* A flat subscription or minimum commitment changes the bill even when usage falls.

## Next Steps

**Taking the lessons in order?** You have finished domain 4 of 5. The completion statement below applies only after you finish Hardware and Network Troubleshooting, objectives **5.1 through 5.6**.

You have now covered all five Core 1 domains. Consolidate with [Hardware and Network Troubleshooting](/a-plus/hardware-network-troubleshooting-core1/), then begin Core 2 with [Operating Systems](/a-plus/operating-systems-windows-linux-macos/). Review [Hardware Components](/a-plus/hardware-components-cpu-ram-storage-motherboards/) for virtualization hardware. Return to the [CompTIA A+ Course](/a-plus-start/).
