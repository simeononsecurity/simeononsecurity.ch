---
title: "Dev Home 已停止支持，如何在 Windows 11 中设置 Dev Drive"
date: 2023-06-15
lastmod: 2026-12-31
toc: true
draft: false
description: "Microsoft 于 2025 年 5 月结束了对 Dev Home 的支持。本文介绍如何在 Windows 11 的设置中创建 Dev Drive。"
tags: ["Dev Home", "Dev Drive", "Windows 开发", "开发工作流程", "可定制的小组件", "计算机配置", "GitHub 集成", "优化存储", "Windows 开发人员", "简化工作流程", "代码管理", "项目监控", "存储优化", "开发工具", "开发人员效率", "Windows 环境", "ReFS 卷格式", "性能优化", "文件系统性能", "GitHub 仓库", "存储解决方案", "Windows 11", "存储管理", "高效协作", "开发资源", "效率工具", "Windows 开发文档", "开发效率", "工作流程优化", "Windows 开发环境"]
cover: "/img/cover/A_cartoon_illustration_depicting_a_developer_working.webp"
coverAlt: "一幅卡通插图，描绘一位开发人员在电脑前工作。"
coverCaption: ""
---

Microsoft 于 2025 年 5 月结束了对 Dev Home 的支持。Windows 11 仍提供 Dev Drive。无需安装 Dev Home，直接在 **Windows 设置**中即可创建。

{{< section-alias "dev-drive为-windows-开发人员优化存储" "dev-drive-的主要功能" >}}

## 在 Windows 11 的设置中创建 Dev Drive

Dev Drive 是一种基于复原文件系统 (ReFS) 的存储卷，针对开发工作负载进行了优化。你需要 Windows 11 内部版本 22621.2338 或更高版本、本地管理员权限，以及至少 50 GB 的可用磁盘空间。Microsoft 列出的最低内存要求为 8 GB，建议使用 16 GB。

1. 打开**设置** > **系统** > **存储** > **高级存储设置** > **磁盘和卷**。选择**创建开发人员驱动器**。
2. 要在不调整分区大小的情况下设置虚拟硬盘，请选择**创建新的 VHD**。输入名称，选择用户配置文件目录下的文件夹，并将容量设为至少 50 GB。Microsoft 建议选择 **VHDX** 和**动态扩展**。按照剩余提示完成创建。
3. 在文件资源管理器中打开**此电脑**，确认新驱动器已显示。将它用于存放源代码仓库、包缓存和生成输出。编辑器等应用程序继续放在原来的驱动器上。

如果要使用物理分区，请选择**调整现有卷的大小**以腾出空间。如果界面显示使用磁盘上未分配空间的选项，也可以选择该选项。你至少需要 50 GB 的未分配空间。调整大小前请备份文件。为新卷设置标签、驱动器号和大小。Windows 在格式化新卷时将其指定为 Dev Drive。Windows 不支持直接将现有卷转换为 Dev Drive。重新格式化卷会擦除其中的内容。

如果未显示**创建开发人员驱动器**，请检查 Windows 更新并重启电脑。如果电脑由单位管理，请向管理员确认策略是否允许使用 Dev Drive。

{{< section-alias "dev-homewindows-开发人员的控制中心" "dev-home-的主要功能" >}}

## Dev Home 曾提供哪些功能

Dev Home 曾是面向 Windows 开发人员的仪表板。它的小组件显示 CPU、GPU、内存、网络和 GitHub 的活动。开发人员可以通过计算机配置工具安装应用、克隆仓库、应用 WinGet 配置并创建 Dev Drive。[2023 年发布视频](https://www.youtube.com/watch?v=bC-60KNgLuE)介绍了当时的 Dev Home 应用。

{{< youtube id="bC-60KNgLuE" >}}

{{< section-alias "结论" >}}

## 参考资料

- [Microsoft Learn：Dev Home 的归档文档](https://learn.microsoft.com/en-us/previous-versions/windows/dev-home/setup)
- [Microsoft Learn：在 Windows 11 上设置 Dev Drive](https://learn.microsoft.com/en-us/windows/dev-drive/)
