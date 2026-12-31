---
title: "Dev Home retirement and Dev Drive setup on Windows 11"
date: 2023-06-15
lastmod: 2026-12-31
toc: true
draft: false
description: "Microsoft ended Dev Home support in May 2025. Set up a Dev Drive in Windows 11 Settings."
tags: ["Dev Home", "Dev Drive", "Windows development", "development workflow", "customizable widgets", "machine configuration", "GitHub integration", "optimized storage", "Windows developers", "simplified workflow", "code management", "project monitoring", "storage optimization", "development tools", "developer productivity", "Windows environment", "ReFS volume format", "performance optimization", "file system performance", "GitHub repositories", "storage solution", "Windows 11", "storage management", "efficient collaboration", "development assets", "productivity tools", "Windows Dev Docs", "development efficiency", "workflow optimization", "Windows development environment"]
cover: "/img/cover/A_cartoon_illustration_depicting_a_developer_working.webp"
coverAlt: "A cartoon illustration of a developer working at a computer."
coverCaption: ""
---

Microsoft ended support for Dev Home in May 2025. Dev Drive is still available in Windows 11. You create one through **Windows Settings** without installing Dev Home.

{{< section-alias "dev-drive-enhanced-storage-for-windows-developers" "key-features-of-dev-drive" >}}

## Set up Dev Drive in Windows 11 Settings

Dev Drive is a storage volume based on the Resilient File System (ReFS), tuned for development workloads. You need Windows 11 build 22621.2338 or later, local administrator permissions, and at least 50 GB of free disk space. Microsoft lists 8 GB of memory as the minimum and recommends 16 GB.

1. Open **Settings** > **System** > **Storage** > **Advanced storage settings** > **Disks & volumes**. Select **Create dev drive**.
2. Select **Create new VHD** to set up a virtual hard disk without resizing a partition. Enter a name, choose a folder under your user profile, and set the capacity to at least 50 GB. Microsoft recommends **VHDX** and **Dynamically expanding**. Finish the prompts to create the volume.
3. Open **This PC** in File Explorer and confirm the new drive appears. Use it for source repositories, package caches, and build output. Keep applications such as your editor on their usual drive.

To use a physical partition, choose **Resize an existing volume** to free space or choose the option for unallocated space on disk if it appears. You need at least 50 GB of unallocated space. Back up your files before resizing. Set the label, drive letter, and size for the new volume. Windows designates a Dev Drive when it formats the new volume. Windows does not support converting an existing volume in place. Reformatting a volume erases its contents.

If **Create dev drive** is missing, check for Windows updates and restart. On a work-managed PC, ask your administrator whether policy allows Dev Drive.

{{< section-alias "dev-home-the-control-center-for-windows-developers" "key-features-of-dev-home" >}}

## What Dev Home used to do

Dev Home was a dashboard for Windows developers. Its widgets showed CPU, GPU, memory, network, and GitHub activity. Its machine configuration tools helped developers install apps, clone repositories, apply a WinGet configuration, and create a Dev Drive. The [2023 launch video](https://www.youtube.com/watch?v=bC-60KNgLuE) introduces the former Dev Home app.

{{< youtube id="bC-60KNgLuE" >}}

{{< section-alias "conclusion" >}}

## References

- [Microsoft Learn: Archived Dev Home documentation](https://learn.microsoft.com/en-us/previous-versions/windows/dev-home/setup)
- [Microsoft Learn: Set up a Dev Drive on Windows 11](https://learn.microsoft.com/en-us/windows/dev-drive/)
