---
title: "Windows Server 2019 与 2022 的比较及何时评估 2025"
date: 2023-02-08
lastmod: 2026-12-29
toc: true
draft: false
description: "比较 Windows Server 2019 与 2022，核对支持期限，为工作负载选择受支持的升级或迁移路径。"
tags: ["Windows Server 2022", "升级", "企业", "安全", "管理", "自动化", "性能", "可扩展性", "Windows Server 2019"]
cover: "/img/cover/An_image_of_a_server_room_with_rows_of_servers_running.webp"
coverAlt: "一张服务器机房的图片，其中有一排运行 Windows Server 2022 的服务器。服务器排列整齐，光线充足，表明这是一个维护良好、高效的 IT 基础设施。"
coverCaption: ""
---

## 介绍

为每个工作负载选择目标版本。如果已记录的依赖项阻碍升级，可暂时保留 Windows Server 2019。若供应商支持 2022 但尚未认证 2025，则迁移到 2022。对于新部署或已确认兼容的工作负载，先评估 2025。

## 在 2019、2022 和 2025 之间选择

| 选择 | 适用条件 | Microsoft 延长支持结束 |
| --- | --- | --- |
| 保留 [2019](https://learn.microsoft.com/en-us/lifecycle/products/windows-server-2019) | 必需的应用程序或驱动程序阻碍迁移。继续打补丁并确定迁移日期。 | 2029 年 1 月 9 日 |
| 迁移到 [2022](https://learn.microsoft.com/en-us/lifecycle/products/windows-server-2022) | 供应商支持 2022，但尚未认证 2025。 | 2031 年 10 月 14 日 |
| 评估 [2025](https://learn.microsoft.com/en-us/lifecycle/products/windows-server-2025) | 工作负载、硬件和供应商均支持新版本，或正在规划新部署。 | 2034 年 11 月 14 日 |

[Microsoft 公布的 Windows Server 维护日期](https://learn.microsoft.com/en-us/windows/release-health/windows-server-release-info#windows-server-major-versions-by-servicing-option)

## 增强的安全功能

Windows Server 2022 默认在协议层启用 TLS 1.3，应用程序也必须支持该协议。安全核心保护依赖兼容的硬件、固件、驱动程序和配置。参阅 [Windows Server 2022 的新增功能](https://learn.microsoft.com/en-us/windows-server/get-started/whats-new-in-windows-server-2022)。

## 改进管理和自动化

Windows Admin Center 也能管理 Server 2019。对于 Server 2022，Microsoft 新增了检查和启用可用安全核心功能的控件。请在目标版本上演练更新、备份和恢复的自动化流程。

## 提高性能和可扩展性

Microsoft 列出的 Server 2022 主机上限为兼容硬件上的 48 TB 内存和 2,048 个逻辑核心。请先测量自身工作负载的吞吐量和延迟，再评估性能收益。

## 按角色和部署类型核对升级路径

对于非群集服务器，Microsoft 列出了使用安装介质从 2019 直接就地升级到 2022 或 2025 的路径。请在[升级矩阵](https://learn.microsoft.com/en-us/windows-server/get-started/install-upgrade-migrate)中核对角色、版本、安装类型和语言。

故障转移群集的操作系统滚动升级每次只能前进一个版本，依次为 2019、2022、2025。请在[角色和功能矩阵](https://learn.microsoft.com/en-us/windows-server/get-started/upgrade-migrate-roles-features)中确认适用流程。 滚动升级仅适用于符合条件的工作负载，例如群集 Hyper-V 或横向扩展文件服务器。Azure Local 上的故障转移群集使用 Lifecycle Manager。

角色矩阵列出 DNS 服务器、DHCP 服务器和 Web 服务器（IIS）均支持就地升级和迁移。需要将角色转移至另一台主机时，请选择迁移。

对于 Active Directory Domain Services，Microsoft 建议[添加新域控制器，然后降级旧域控制器](https://learn.microsoft.com/en-us/windows-server/identity/ad-ds/deploy/upgrade-domain-controllers)。对于 Azure VM，请遵循 [Azure VM 升级流程](https://learn.microsoft.com/en-us/azure/virtual-machines/windows-in-place-upgrade)，并核对托管磁盘要求。

## 结论

对于兼容的工作负载，优先评估 2025。如有兼容性要求，则选择 2022。为继续使用 2019 的每个例外设定期限。排期之前确认路径、测试恢复并记录回滚条件。
