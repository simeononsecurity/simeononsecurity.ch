---
title: "组策略未应用？用 GPResult 排查原因"
date: 2026-12-29
lastmod: 2026-12-29
toc: true
draft: false
description: "用 GPResult 排查组策略未应用的原因，查找缺失的链接、安全筛选导致的拒绝，以及被其他 GPO 覆盖的设置。"
genre: ["Windows 管理", "系统故障排查"]
tags: ["组策略", "GPResult", "Active Directory", "GPO 优先级"]
cover: "/img/cover/group-policy-gpresult-diagnostics.webp"
coverAlt: "工作站旁的插图：放大镜下是几张叠在一起的报告"
coverCaption: ""
---

你在 Active Directory 中配置了计算机策略，工作站却仍在使用旧设置。为什么组策略没有应用？在受影响的计算机上运行 GPResult，按顺序检查三项。**GPO 是否在作用域内？计算机是否通过了安全筛选？该设置最终以哪个 GPO 为准？**

完成本实验后，你将得到六份 HTML 报告，以及一份将每项变更与其结果对应起来的诊断记录。如需回顾链接和继承，请阅读[组策略对象说明](/articles/what-are-gpos-group-policy-objects/)。

<!--more-->

## 准备一个测试 OU 并采集报告

使用一个非生产 Active Directory 域、一个名为 `GPResult-Lab` 的组织单位，以及一台已加入域、名为 `LAB-PC01` 的 Windows 11 Pro 或 Enterprise x64 工作站。将**计算机账户**直接放入测试 OU。使用有权管理实验 GPO 及其链接的账户，并确保你在客户端具有本地管理员权限。

在组策略管理控制台（GPMC）中创建两个未链接的 GPO，分别命名为 `LAB-GP-Target` 和 `LAB-GP-Override`。在两个 GPO 中均编辑 **计算机配置 > 策略 > 管理模板 > 系统 > 显示高度详细的状态消息**。将目标 GPO 中的设置设为 **已启用**，将覆盖 GPO 中的设置设为 **已禁用**。两个 GPO 的计算机配置本身均保持启用，保留默认的安全筛选，无需添加 WMI 筛选器。开始前，检查测试 OU 的组策略继承情况，确认有无相互竞争的 GPO。参见 Microsoft 关于[详细状态消息设置](https://learn.microsoft.com/en-us/windows/client-management/mdm/policy-csp-admx-logon#verbosestatus)的文档。

在 `LAB-PC01` 上以管理员身份打开**命令提示符**，运行以下命令。每次重新运行实验时使用新的本地文件夹。等待计算机策略处理成功后再保存报告。 请逐行执行命令。如果创建或进入文件夹失败，或者策略刷新失败，请停止操作。

```cmd
set "GPRESULT_RUN=%USERPROFILE%\GPResult-Lab-%RANDOM%-%RANDOM%"
mkdir "%GPRESULT_RUN%" && cd /d "%GPRESULT_RUN%"
gpupdate /target:computer /force
gpresult /scope computer /h 01-scope-before.html
```

打开 HTML，核对计算机名称、上次策略处理时间以及域控制器。在计算机结果中搜索 GPO 名称，再查找策略设置及其**胜出的 GPO**。GPResult 读取上次处理得到的策略结果集（RSoP）。GPUpdate 请求重新处理策略。参见 Microsoft 的 [GPResult](https://learn.microsoft.com/en-us/windows-server/administration/windows-commands/gpresult) 和 [GPUpdate](https://learn.microsoft.com/en-us/windows-server/administration/windows-commands/gpupdate) 命令参考。

## 对比三组变更前后的报告

下文是展示预期结果的**报告摘录示例**。请在 Windows 上生成自己的 HTML，并在诊断记录中逐字引用实际报告中的消息。

### 1. GPO 不在作用域内

两个 GPO 均未链接时，`01-scope-before.html` 的已应用列表和已拒绝列表都应省略 `LAB-GP-Target`。在 GPMC 中，确认 `GPResult-Lab`、所有适用的父级容器或站点均没有目标 GPO 的链接。将目标 GPO 链接到测试 OU。覆盖 GPO 保持未链接。

```cmd
gpupdate /target:computer /force
gpresult /scope computer /h 01-scope-after.html
```

| 报告 | 预期摘录 |
|--------|------------------|
| **变更前** | 未出现 `LAB-GP-Target` |
| **变更后** | `LAB-GP-Target` 已应用。目标 GPO 胜出，设置为 **已启用**。 |

### 2. 安全筛选拒绝应用 GPO

保留目标 GPO 的链接。在目标 GPO 的 **委派 > 高级** 权限设置中，继续允许 **经过身份验证的用户**（Authenticated Users）**读取**，取消 **应用组策略** 对应的 **允许** 勾选。保持“拒绝”框未勾选，并核实实验计算机没有通过其他途径获得应用权限。刷新策略并保存变更前的报告。

```cmd
gpupdate /target:computer /force
gpresult /scope computer /h 02-security-before.html
```

在目标 GPO 的 **作用域 > 安全筛选** 中，将 `LAB-PC01` 作为计算机对象添加。确认该计算机现已获得**读取**和**应用组策略**权限。刷新策略并保存变更后的报告。 如果列表未显示该计算机，请在对象选择器中选择 **对象类型 > 计算机**。

```cmd
gpupdate /target:computer /force
gpresult /scope computer /h 02-security-after.html
```

| 报告 | 预期摘录 |
|--------|------------------|
| **变更前** | `LAB-GP-Target` 因安全筛选被列为已拒绝 |
| **变更后** | `LAB-GP-Target` 已应用。目标 GPO 胜出，设置为 **已启用**。 |

### 3. 另一 GPO 的设置优先生效

保留目标 GPO 正常工作所需的权限。把 `LAB-GP-Override` 链接到同一 OU，并将其设为**链接顺序 1**。在同一个 OU 中，链接顺序编号最小的 GPO 通常优先。参见 Microsoft 的[组策略处理规则](https://learn.microsoft.com/en-us/windows-server/identity/ad-ds/manage/group-policy/group-policy-processing)。

```cmd
gpupdate /target:computer /force
gpresult /scope computer /h 03-precedence-before.html
```

在 OU 的**已链接的组策略对象**选项卡中，将 `LAB-GP-Target` 移至链接顺序 1。两个链接均保持启用。刷新策略并保存变更后的报告。

```cmd
gpupdate /target:computer /force
gpresult /scope computer /h 03-precedence-after.html
```

| 报告 | 预期摘录 |
|--------|------------------|
| **变更前** | 两个 GPO 均已应用。覆盖 GPO 胜出，设置为 **已禁用**。 |
| **变更后** | 两个 GPO 均已应用。目标 GPO 胜出，设置为 **已启用**。 |

## 保存诊断记录并恢复实验环境

以下是已填写的模板示例。将每组报告附加到工单或获准使用的证据存储库，记录**每份报告中的处理时间和域控制器**。HTML 包含计算机、账户、组和策略设置等信息，请限制访问。

| 记录字段 | 实验示例 |
|--------------|-------------|
| **目标** | `LAB-PC01`，计算机作用域，OU 为 `GPResult-Lab` |
| **预期设置** | 显示高度详细的状态消息，**已启用** |
| **作用域** | `01-scope-before.html` / `01-scope-after.html`。添加了 OU 链接，目标 GPO 随后出现在结果中并得到应用。 |
| **安全性** | `02-security-before.html` / `02-security-after.html`。向测试计算机授予读取和应用权限后，拒绝消失。 |
| **优先级** | `03-precedence-before.html` / `03-precedence-after.html`。将目标 GPO 移至链接顺序 1，优先生效的 GPO 从覆盖 GPO 变为目标 GPO。 |

为每个 HTML 文件将以下字段复制到工单。

```text
报告文件：
保存时间和时区：
上次计算机策略处理时间：
域控制器：
GPO 状态或拒绝原因：
获胜的 GPO 与设置值：
```

如果报告仍未反映最新状态，或策略刷新失败，请打开**事件查看器 > 应用程序和服务日志 > Microsoft > Windows > GroupPolicy > Operational（操作）**。根据 **ActivityID** 找到失败的处理周期，再检查记录的错误和负责处理策略的域控制器。修改后，确认域复制已将新的 GPO 和链接状态同步到客户端，然后再进行其他更改。若是用户端问题，请在受影响用户的会话中运行 `gpresult /scope user /h user.html` 收集结果。关于如何关联事件，请参阅 Microsoft 的[组策略故障排查指南](https://learn.microsoft.com/en-us/troubleshoot/windows-server/group-policy/applying-group-policy-troubleshooting-guidance)。

结束后，仅移除两条实验链接，刷新计算机策略并采集清理报告。确认两项实验 GPO 均未出现，并将设置与初始基线对比。为每项诊断判断保留变更前后的报告，方便下一位管理员了解变更内容和原因。
