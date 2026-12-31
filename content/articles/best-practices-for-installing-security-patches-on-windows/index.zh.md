---
title: "在 Windows 中安装累积安全更新"
date: 2023-03-22
lastmod: 2026-12-31
toc: true
draft: false
description: "了解如何在 Windows 中安装累积安全更新，并遵循建议的做法来保护系统免受网络攻击。"
tags: ["Windows", "安全更新", "网络安全", "系统安全", "Microsoft", "累积更新", "补丁管理", "数据备份", "Spectre Meltdown", "加密", "系统漏洞", "系统更新", "补丁部署", "非生产环境", "系统配置", "IT安全", "补丁管理系统", "漏洞扫描", "发行说明", "系统维护"]
cover: "/img/cover/best-practices-for-installing-security-patches-on-windows.webp"
coverAlt: "一名背景多元的技术人员坐在桌前，显示器上打开了 Windows 更新页面。周围摆放着技术设备，蓝绿色灯光映照着昏暗的环境。"
coverCaption: ""
---

**在 Windows 中安装累积安全更新**

Microsoft 发布**累积安全更新**来修复 Windows 漏洞。请选择与已安装的 Windows 版本和处理器架构匹配的更新。更新包包含对应服务基线的早期修复和最新修复。

## 安装累积安全更新的重要性

**累积安全更新**对于保护 Windows 系统至关重要。它们会修复攻击者可能利用的漏洞和安全缺陷。不安装这些更新可能导致严重的安全问题和数据泄露。

## 了解累积安全更新

安装**累积更新**后，无须逐个安装以往的每月补丁。从 Windows 11 24H2 开始，从 Microsoft Update Catalog 安装时仍需要先应用目标更新列出的检查点更新。请参阅 [Microsoft 检查点累积更新指南](https://learn.microsoft.com/en-us/windows/deployment/update/catalog-checkpoint-cumulative-updates)。

______

## 安装累积安全更新的步骤

在 Windows 中安装**累积安全更新**只需几个简单步骤：

1. **检查更新：**在 Windows 11 上打开**设置 > Windows 更新**，或从“开始”菜单搜索 Windows 更新。选择**检查更新**。受管电脑应遵循组织的更新计划。

2. **下载并安装：**优先使用可用的 Windows 更新，它会自动处理检查点先决条件。从目录手动安装时，选择匹配架构的软件包，按顺序安装所需的检查点，再安装目标更新。

3. **重新启动：** 安装完成后，重新启动计算机以应用更新。即使系统没有提示，也要重新启动，因为有些更新要等重启后才会生效。

4. **验证已安装的更新：**在 Windows 11 中打开**设置 > Windows 更新 > 更新历史记录**，查找 KB 编号。在“开始”菜单中搜索 **`winver`**，将当前运行的 OS 内部版本与 [Microsoft 的 Windows 11 发行历史](https://learn.microsoft.com/en-us/windows/release-health/windows11-release-information)中对应 Windows 版本的条目核对。[Windows 更新常见问题](https://support.microsoft.com/en-us/windows/deployment/updates-lifecycle/windows-update-faq)列出了菜单路径。

**核对示例。** [KB5066835](https://support.microsoft.com/help/5066835) 在 Windows 11 24H2 上对应内部版本 **26100.6899**，在 25H2 上对应 **26200.6899**。如果已经安装了更新的累积更新，请在同一表格中核对该更新的 KB 编号和内部版本。如果设备仍低于本版本的目标内部版本，请先记录当前内部版本、目标 KB 以及更新历史记录中的错误，再重试。

**阅读发行说明**，确认哪些功能或设置需要额外操作。有关 Spectre 和 Meltdown 缓解措施适用的注册表设置及性能影响，请参阅 [Microsoft 的 Windows 客户端指南](https://support.microsoft.com/en-us/topic/kb4073119-windows-client-guidance-for-it-pros-to-protect-against-speculative-execution-side-channel-vulnerabilities-35820a8a-ae13-1299-88cc-357f104f5b11)。

这些步骤有助于让 Windows 保持最新安全补丁，并保护系统免受网络威胁。

______

## 安装累积安全更新的最佳实践

遵循以下最佳实践，正确安装**累积安全更新**。

### 阅读补丁说明

安装**累积安全更新**之前，请仔细阅读**发行说明**。其中包含补丁的重要信息，例如已知问题、系统要求和先决条件。阅读发行说明有助于确认补丁与系统兼容，并避免安装问题。

例如，**Windows 10 的 2021 年 3 月更新** [KB5000802](https://support.microsoft.com/help/5000802) 会导致 2004 和 20H2 版本从部分应用向某些打印机打印时崩溃。已知问题条目介绍了故障表现和 Microsoft 发布的修复更新。

**有些补丁安装后可能还需要额外配置或更改设置。** 每项更新的发行说明会提供相关信息。请仔细遵循说明，正确安装和配置补丁。

简而言之，安装累积安全更新前阅读发行说明很重要。这样有助于避免问题并正确安装更新。```

### 累积补丁

计划手动安装前，先核对**更新渠道**。Windows 更新或 WSUS 会处理检查点。在 Microsoft Update Catalog 中打开目标更新的下载窗口，找出此前所需的检查点，然后再准备离线安装包。

**不过，仍要查看每个补丁的发行说明，确认它包含此前的所有补丁。** 通常确实如此，但也有例外。在上一次累积更新发布后推出的补丁，可能没有包含在最新累积更新中，需要单独安装。

**单独检查配置变更。** 最新的发行说明可能未提及环境仍需的旧设置，例如部分 Spectre 和 Meltdown 缓解措施的注册表项。请查阅对应功能的原始指南。

累积补丁通常包含此前所有安全更新和补丁。即便如此，仍要查看发行说明，确认系统受到保护。

### 额外要求

部署前，检查**额外要求**。Spectre 和 Meltdown 的适用缓解设置取决于漏洞和系统配置。应在有代表性的设备上测试性能影响。

**为避免问题，请查看发行说明并满足额外要求。** 这些要求可能包括设置新选项或修改现有配置。更改之前，先了解系统的工作方式。

了解**累积安全更新**的额外要求有助于保护系统。请留出时间检查发行说明和相关要求。

### 备份数据

安装任何更新或补丁之前，最好先备份数据，尤其是在安装**累积安全更新**之前。这些更新可能对系统产生重大影响。如果安装过程中出现问题，你就能从备份中恢复数据。

你可以使用外置硬盘、Dropbox 或 Google Drive 等云存储服务，或 Acronis、EaseUS 等备份软件。无论采用哪种方法，都要完整备份系统和数据，并将备份存放在安全的位置。

安装补丁前，创建还原点也是一个好做法。还原点是系统配置和设置的快照，出现问题时可用来恢复到以前的状态。

在安装**累积安全更新**之前备份数据并创建还原点，有助于在安装失败时保护系统和数据。

### 定期安装补丁

定期安装**累积安全更新**以保护系统。这些补丁会修复新出现的漏洞和安全问题。

例如，Microsoft 在 2021 年发布了多个补丁来修复 PrintNightmare 漏洞。该漏洞允许攻击者远程控制受害者的系统。安装 Microsoft 发布的补丁可以防御这类攻击。

及时安装补丁有助于让系统使用最新安全措施。这能降低潜在攻击风险，并帮助系统稳定运行。

### 在非生产环境中测试

将**累积安全更新**安装到生产环境之前，先在非生产环境中测试。这样可以发现补丁可能引起的问题。

例如，假设生产环境中运行着一个 Web 应用。在安装新的安全补丁之前，先在非生产环境中测试，确认它不会造成兼容性或性能问题。

在非生产环境中测试，可以在问题影响线上应用之前发现并修复问题。这能降低未经测试的补丁造成服务中断或数据丢失的风险。

在非生产环境中测试有助于确认补丁不会对生产环境造成负面影响。

### 使用补丁管理系统

**补丁管理系统**是一种自动化工具，可帮助在多个系统上管理和部署**累积安全更新**。它能自动执行补丁部署，减少保持系统最新状态所需的时间和精力。

**Microsoft System Center Configuration Manager (SCCM)** 是一种常见的补丁管理系统，可用于在组织内管理和部署补丁。集中式控制台让你更容易跟踪并向多个系统部署补丁。

补丁管理系统的优点包括：

- **自动部署补丁：** 自动执行补丁部署，减少更新系统所需的时间和精力。
- **集中管理：** 通过一个控制台跟踪并向多个系统部署补丁。
- **报告和合规性：** 帮助确认系统已更新并符合安全策略。

补丁管理系统能简化部署流程并帮助所有系统保持更新，从而降低安全漏洞和服务中断的风险。```

______

## 结论

在 Windows 中安装**累积安全更新**对于保护系统至关重要。遵循本文中的步骤和最佳实践，正确安装更新并保持系统最新。安装任何更新之前都要备份数据，并在将补丁部署到生产环境前定期在非生产环境中测试。这些做法有助于降低网络攻击风险并保护系统。

## 参考资料：

[1] Microsoft. (2021, 1 月 12 日). Security Update Guide. 2023 年 3 月 22 日查阅：https://msrc.microsoft.com/update-guide/

[2] Microsoft. (2021, 8 月 11 日). System Center Configuration Manager (SCCM). 2023 年 3 月 22 日查阅：https://docs.microsoft.com/en-us/mem/configmgr/core/understand/introduction

[3] Acronis. (2022). Acronis True Image. 2023 年 3 月 22 日查阅：https://www.acronis.com/en-us/products/true-image/

[4] EaseUS. (2022). Todo Backup. 2023 年 3 月 22 日查阅：https://www.easeus.com/backup-software/

[5] National Institute of Standards and Technology. (2022, 2 月 10 日). Guide to Enterprise Patch Management Technologies. 2023 年 3 月 22 日查阅：https://nvlpubs.nist.gov/nistpubs/SpecialPublications/NIST.SP.800-40r3.pdf

[6] National Cyber Security Centre. (2021). 10 Steps to Cyber Security. 2023 年 3 月 22 日查阅：https://www.ncsc.gov.uk/guidance/10-steps-to-cyber-security
