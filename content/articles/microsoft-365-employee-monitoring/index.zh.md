---
title: "雇主能在 Microsoft 365 中看到什么：Teams、文件和 Copilot"
date: 2026-12-03
lastmod: 2026-12-03
toc: true
draft: false
description: "了解谁能查看 Microsoft 365 中的 Teams 出席情况、工作文件、已删除聊天和 Copilot 提示，以及受管理设备会带来哪些变化。"
genre: ["隐私", "网络安全"]
tags: ["Microsoft 365", "员工监控", "Microsoft Teams", "Microsoft Purview", "Viva Insights", "Microsoft Copilot"]
cover: "/img/cover/microsoft-365-employee-monitoring.webp"
coverAlt: "笔记本电脑的编辑插图，屏幕上分别显示活动、会议和文档面板"
coverCaption: ""
---

雇主有多种方式查看**你在 Microsoft 365 工作帐户中的活动和内容**。Teams 会议组织者可能会看到你何时加入。拥有指定报告角色的人可能会看到你的消息数量，而具备相应权限的合规调查人员可能会检索按保留策略保存的消息。每种视图的用途都不同，具体取决于**谁有访问权限、哪些设置适用，以及哪些数据仍然存在**。[Microsoft 365 使用情况报告](https://learn.microsoft.com/en-us/microsoft-365/admin/activity-reports/activity-reports) · [Teams 出席报告策略](https://learn.microsoft.com/en-us/microsoftteams/teams-analytics-and-reports/meeting-attendance-report) · [Microsoft Purview eDiscovery](https://learn.microsoft.com/en-us/purview/edisc)

## 谁能在 Microsoft 365 中看到什么？

先看**此人的角色，以及他们想回答什么问题**。组织会议的经理通过组织者角色获得访问权限。同一位经理若要查看带姓名的使用情况报告或搜索保留内容，还需要单独的权限。

| Microsoft 365 功能 | 通常谁有访问权限 | 功能显示什么 |
|---|---|---|
| **Adoption Score** (采用度评分) | 符合条件的管理员和读取者角色 | 组织级采用情况，以及可选的群组汇总 |
| **使用情况报告** | 已分配的报告角色和符合条件的管理员角色 | 活动数量和最近活动日期，默认隐藏姓名 |
| **Teams 出席情况** | 会议组织者和符合条件的共同组织者 | 策略允许时显示出席情况和时间 |
| **Viva Insights** | 已启用的经理和负责人 | 汇总的协作模式，并受隐私阈值限制 |
| **Purview Audit** | 获授权的审计用户 | 受支持事件的记录 |
| **Purview eDiscovery** | 获授权的调查人员 | 调查范围内可搜索的内容 |

*遇到具体事件时，先确认是哪项功能生成了记录，再根据数量、时间戳或搜索结果作出判断。*

## 如何理解 Teams 活动和出席情况

### Adoption Score 和带姓名的使用情况报告

**Adoption Score**汇总组织对 Microsoft 365 的使用情况。Microsoft 也支持可选的群组级报告，例如按部门或地区查看。**Teams User Activity 报告**是另一项使用情况报告，按用户列出私人聊天消息、频道帖子和回复、通话及会议数量。[Adoption Score 概览](https://learn.microsoft.com/en-us/microsoft-365/admin/adoption/adoption-score) · [Adoption Score 隐私控制](https://learn.microsoft.com/en-us/microsoft-365/admin/adoption/privacy) · [Teams User Activity 报告](https://learn.microsoft.com/en-us/microsoft-365/admin/activity-reports/microsoft-teams-user-activity-preview)

Microsoft 默认会在使用情况报告中隐藏**用户、群组和站点标识符**。全局管理员可以更改此设置。**Usage Summary Reports Reader** 角色仍会收到不含用户详情的摘要。Microsoft 表示，报告通常会在 24 至 72 小时内生成。[使用情况报告角色和隐私设置](https://learn.microsoft.com/en-us/microsoft-365/admin/activity-reports/activity-reports)

留意 Teams 报告中的**音频时长**。Microsoft 将此字段定义为用户发送或接收音频的通话或会议参与时间。记录为 45 分钟，并不能说明某人说了多久。[Teams 指标定义](https://learn.microsoft.com/en-us/microsoft-365/admin/activity-reports/microsoft-teams-user-activity-preview)

### 会议出席情况和通话质量

**出席报告**针对单场会议。Teams 管理员可以将报告设为关闭、始终开启，或交由组织者决定。报告可用时，组织者和符合条件的共同组织者可以访问。[会议出席策略](https://learn.microsoft.com/en-us/microsoftteams/teams-analytics-and-reports/meeting-attendance-report) · [组织者和共同组织者的访问权限](https://support.microsoft.com/en-us/teams/meetings/manage-meeting-attendance-reports-in-microsoft-teams)

两项独立的策略设置分别控制**是否包含参会者**和**参会者详情**。如果策略允许参会者自行选择，他们可以通过 **Identify me in attendance reports** 决定是否出现在报告中。详情设置决定报告是否包含加入时间、离开时间和时长，或只列出参会者。[出席策略选项](https://learn.microsoft.com/en-us/microsoftteams/teams-analytics-and-reports/meeting-attendance-report)

通话断续时，支持团队会用 **Call Quality Dashboard** 查看整体质量趋势，并用 **Call Analytics** 诊断具体通话或会议。访问权限取决于 Teams 角色。这些工具有助于排查连接不佳的问题。出席报告则用于确认谁加入了会议。[Call Quality Dashboard 设置和角色](https://learn.microsoft.com/en-us/microsoftteams/turning-on-and-using-call-quality-dashboard) · [Teams Call Analytics](https://learn.microsoft.com/en-us/microsoftteams/use-call-analytics-to-troubleshoot-poor-call-quality)

**示例：**在一场虚构的项目会议中，报告显示某位参会者于 10:04 加入，并于 10:26 离开。该行记录了本次会话的**22 分钟连接时间**。要确认谁接下了后续工作，请查看会议记录或任务记录。出席报告回答的是另一个问题。

### Viva Insights 向经理显示什么

**Viva Insights**会向已启用的经理和负责人显示汇总的协作模式，例如会议所用时间。Microsoft 区分了**团队最小人数**和**群组最小人数**：前者有助于确定经理是否符合条件，后者会在适用视图中隐藏人数低于阈值的群组结果。Microsoft 将这些设置的最低值定为五人，也允许设置更高阈值。经理的访问权限还取决于配置。[Viva Insights 经理设置](https://learn.microsoft.com/en-us/viva/insights/advanced/setup-maint/manager-settings) · [Viva Insights 隐私保护](https://learn.microsoft.com/en-us/viva/insights/advanced/privacy/privacy)

**示例：**如果组织将群组最小人数设为八人，而某个群组一周内只有六人在 Outlook 和 Teams 中处于活动状态，Viva 就会在应用此阈值的视图中隐藏组织洞察。人数更多的活跃群组汇总数据，可以帮助团队讨论重复会议。评估个人贡献时，请参考**工作成果以及与员工的沟通**。

## 文件和已删除消息会怎样？

### 审计记录和可搜索内容

**Microsoft Purview Audit**会记录受支持的操作。例如，拥有审计权限的调查人员可以搜索 SharePoint 下载记录，并查看记录的操作、用户、时间戳和项目。**eDiscovery**会在受支持的位置搜索消息或文档等内容。访问权限取决于分配的权限和案件范围。[审计活动](https://learn.microsoft.com/en-us/purview/audit-log-activities#file-and-page-activities) · [审计记录属性](https://learn.microsoft.com/en-us/purview/audit-log-detailed-properties) · [eDiscovery 权限](https://learn.microsoft.com/en-us/purview/edisc-permissions)

**Audit (Standard)** 的默认保留期为 180 天。使用 **Audit (Premium)** 时，符合条件用户的 Exchange Online、SharePoint、OneDrive 和 Microsoft Entra 审计记录默认保留一年。其他活动通常默认保留 180 天。适用时，自定义审计保留策略优先。[Purview 审计保留策略](https://learn.microsoft.com/en-us/purview/audit-log-retention-policies)

这些期限适用于**事件记录**。原始文档或聊天有各自的保留规则。

{{< figure src="purview-audit-retention-comparison.webp" alt="柱状图比较 Audit Standard 默认 180 天与 Premium 对符合条件工作负载默认一年的保留期" caption="适用的审计保留期取决于工作负载、用户许可证和自定义策略" >}}

### SharePoint 版本和前员工的 OneDrive

**版本历史记录**会在 SharePoint 和 OneDrive 的版本限制内保存文件的早期版本。它有助于回答：“更改之前文件里写了什么？”**审计日志**有助于回答：“哪个帐户对这个文件执行了受支持的操作？”文件本身的访问权限则取决于共享权限和管理流程。[SharePoint 和 OneDrive 版本历史限制](https://learn.microsoft.com/en-us/sharepoint/document-library-version-history-limits)

员工离职后，删除帐户可能会通过 **OneDrive 委派**让经理继续访问。Microsoft 说明，如果已配置，默认会自动委派给列出的经理，也可以指定第二位所有者。删除帐户后，OneDrive 默认保留 30 天，并且可以调整。[OneDrive 保留和删除](https://learn.microsoft.com/en-us/sharepoint/retention-and-deletion)

### 已删除的 Teams 聊天

删除消息会从 Teams 中移除可见副本。**保留策略或 eDiscovery 保全**可能会保存合规副本，获授权的调查人员仍可找到它。副本保留多久取决于适用的策略或保全措施。在 Teams 中共享的文件则在 SharePoint 或 OneDrive 中有自己的生命周期。[Teams 保留策略](https://learn.microsoft.com/en-us/purview/retention-policies-teams) · [在 eDiscovery 中查找 Teams 内容](https://learn.microsoft.com/en-us/purview/edisc-search-teams)

{{< figure src="teams-message-deletion-and-hold.webp" alt="示意图显示已删除的 Teams 消息从聊天视图中消失，同时保全措施保存了可搜索的合规副本" >}}

## 谁能看到 Microsoft 365 Copilot 提示？

**Microsoft 365 Copilot**遵循登录用户对组织内容的访问权限。例如，如果 SharePoint 中的策略草稿已共享给组织内所有人，Copilot 可能会向有权访问的人显示该草稿。调查意外结果时，请检查**谁有权打开该文件**。[Microsoft Copilot 数据隐私和访问权限](https://learn.microsoft.com/en-us/copilot/microsoft-365/microsoft-365-copilot-privacy)

**Copilot 交互记录**遵循单独的规则。审计记录描述活动和访问过的资源。Microsoft 说明，提示和回复文本保存在用户 Exchange 邮箱的隐藏文件夹中。获授权的调查人员可以通过 eDiscovery 搜索符合条件的内容。**保留策略**决定适用交互的保留和删除方式。[Copilot 审计架构](https://learn.microsoft.com/en-us/copilot/plan/architecture-data-protection-auditing) · [eDiscovery 中的 Copilot 数据](https://learn.microsoft.com/en-us/purview/edisc-search-copilot-data) · [Copilot 保留策略](https://learn.microsoft.com/en-us/purview/retention-policies-copilot)

## 使用个人笔记本电脑会改变雇主能看到的内容吗？

即使使用个人设备，只要登录并使用 Teams、OneDrive 或其他工作服务，也会产生**工作帐户活动**。Microsoft Entra 登录日志记录身份验证信息，包括用户、应用和登录状态。[Microsoft Entra 登录日志](https://learn.microsoft.com/en-us/entra/identity/monitoring-health/concept-sign-ins)

**注册 Intune**会让获授权的员工看到设备型号和序列号等标识符。Microsoft 表示，个人浏览历史不属于注册后可见的信息。这只说明注册本身带来的可见范围。有关个人设备工作策略的更多信息，请参阅[自带设备策略指南](/articles/the-challenges-and-opportunities-of-implementing-a-byod-policy/)。[Intune 注册时可见的信息](https://learn.microsoft.com/en-us/intune/intune-service/user-help/what-info-can-your-company-see-when-you-enroll-your-device-in-intune)

对于受 **Microsoft Defender for Endpoint** 管理的终端，拥有相应权限的安全分析人员可能会看到网络连接事件。文档中的 `DeviceNetworkEvents` 表包含远程 URL 或域字段。记录的连接可能来自应用或后台进程。将连接解释为个人浏览活动之前，请先检查发起连接的进程。[Defender 网络事件字段](https://learn.microsoft.com/en-us/defender-xdr/advanced-hunting-devicenetworkevents-table) · [Defender Advanced Hunting 访问权限](https://learn.microsoft.com/en-us/defender-xdr/advanced-hunting-overview)

{{< youtube id="JAN-NApZlCA" title="Microsoft Teams 正在监视你 | 看看它能看到什么" enable="true" >}}

## 可以问 IT 或 HR 什么？

1. **找到工作场所的隐私通知。**询问哪些 Microsoft 365 服务和设备工具会收集数据、组织为何使用这些数据，以及谁能看到带姓名的记录。
2. **询问具体操作。**针对 Teams 会议，查看出席策略和组织者的访问权限。针对已删除聊天或 Copilot 交互，询问保留策略和保全措施。
3. **单独检查设备注册情况。**如果设备已注册 Intune，请打开 **Company Portal → Device Details**，查看组织如何分类该设备。也要询问 IT 适用哪些安全工具或工作配置。
4. **如果你是经理，先明确要做的决定。**使用足以解决问题的最少详细视图。例如，先检查重复会议是否占用了过多团队时间，再索取带姓名的出席记录。

对于英国的工作场所，**Information Commissioner’s Office** 在员工监控指南中讨论了合法依据、透明度、必要性和比例原则。Microsoft 也为评估如何部署和使用 Office 365 的组织提供**数据保护影响评估指南**。请从适用于你工作场所的规则和通知开始。[ICO 员工监控指南](https://ico.org.uk/for-organisations/uk-gdpr-guidance-and-resources/employment/monitoring-workers/data-protection-and-monitoring-workers/) · [Microsoft Office 365 数据控制者指南](https://learn.microsoft.com/en-us/compliance/regulatory/gdpr-dpia-office365)

当有人说 Microsoft 365 会跟踪某项活动时，**请询问报告或策略的名称**。答案会说明哪些角色有访问权限、记录测量什么，以及组织是否仍保留原始内容。

## 参考资料

- [Microsoft 365 报告和标识符隐私设置](https://learn.microsoft.com/en-us/microsoft-365/admin/activity-reports/activity-reports)
- [Microsoft Teams 出席和参与策略](https://learn.microsoft.com/en-us/microsoftteams/teams-analytics-and-reports/meeting-attendance-report)
- [Microsoft Viva Insights 隐私保护](https://learn.microsoft.com/en-us/viva/insights/advanced/privacy/privacy)
- [Microsoft Purview Audit](https://learn.microsoft.com/en-us/purview/audit-solutions-overview) 和 [Microsoft Purview eDiscovery](https://learn.microsoft.com/en-us/purview/edisc)
- [Microsoft Copilot 数据、隐私和安全](https://learn.microsoft.com/en-us/copilot/microsoft-365/microsoft-365-copilot-privacy)
- [数据保护和员工监控，英国 Information Commissioner’s Office](https://ico.org.uk/for-organisations/uk-gdpr-guidance-and-resources/employment/monitoring-workers/data-protection-and-monitoring-workers/)
- [Microsoft Teams 正在监视你 | 看看它能看到什么，The Future Workplace](https://www.youtube.com/watch?v=JAN-NApZlCA)
