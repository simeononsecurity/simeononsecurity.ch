---
title: "GPResult：排查未生效的 Windows 组策略"
date: 2026-12-29
lastmod: 2026-12-29
toc: true
draft: false
description: "使用 GPResult 查找遗漏或被拒绝的 Windows 组策略对象，并找出提供当前生效设置的 GPO。"
genre: ["Windows 管理", "Active Directory"]
tags: ["GPResult", "组策略", "故障排除"]
cover: "/img/cover/A_symbolic_art-style_image_illustrating_a_network_of_interc.webp"
coverAlt: "深色背景上的相连齿轮。"
coverCaption: ""
---

为什么 Windows 设置没有应用到指定的用户或计算机？**GPResult** 会报告指定账户或设备的**策略结果集（RSoP）**。通过 HTML 报告，判断组策略对象（GPO）是未出现、被拒绝，还是已经应用但同一项设置由其他策略优先生效。

- **运行位置。** 在已加入 Active Directory 域且出现问题的 Windows 11 或 Windows Server 设备上打开命令提示符。
- **准备事项。** 确认预期的 GPO 和设置。检查用户策略时使用受影响用户的会话，检查计算机策略时使用以管理员权限打开的命令提示符。
- **所需时间和难度。** 收集并阅读第一份报告大约需要 5 至 10 分钟。阅读报告无需更改域策略。

## 在受影响的计算机上生成报告

在受影响用户的会话中运行第一条命令，生成用户策略报告。要生成计算机策略报告，请在同一设备上以管理员权限打开命令提示符并运行第二条命令。

```bat
gpresult /scope user /h "%TEMP%\gp-user.html"
gpresult /scope computer /h "%TEMP%\gp-computer.html"
```

从运行命令的账户的临时文件夹中打开报告文件。如果文件已存在，请另取文件名以保留上一份报告。比较结果前，先核对报告中的用户或计算机和策略处理时间。要查看同一作用域的文本摘要，请运行 `gpresult /scope user /r` 或 `gpresult /scope computer /r`。[GPResult 命令参考](https://learn.microsoft.com/en-us/windows-server/administration/windows-commands/gpresult)列出了报告选项和各平台的具体说明。

在 Windows ARM64 上，用 `"%SystemRoot%\SysWOW64\gpresult.exe"` 替代 `gpresult`，参数保持不变。如果 [Windows Server Core](https://learn.microsoft.com/en-us/troubleshoot/windows-server/group-policy/agpm-gpresult-not-working) 不接受 `/h`，请使用 `/r` 生成摘要，并按下文检查事件日志。

## 阅读报告并确定下一步检查

| 报告内容 | 下一步检查 |
| --- | --- |
| GPO 出现在被拒绝或被筛除的策略列表中 | 阅读报告给出的原因。检查安全筛选、WMI 筛选，或 GPO 中的相关部分是否已禁用。 |
| 两个列表中都没有该 GPO | 核对账户所在的 OU、已启用的链接、继承状态和组策略处理事件。 |
| GPO 已应用，但设置与预期不同 | 在报告中找到对应的设置，并检查由哪个 GPO 提供。在组策略管理控制台（GPMC）中比较优先级。 |

**示例。** Ana 登录 `PC-01`，预期 `Pilot-User` 从“开始”菜单中移除“运行”。用户报告显示 `Pilot-User` 被安全筛选拒绝。检查 Ana 是否属于指定的试点组，并在 GPMC 中检查该 GPO 的**读取**和**应用组策略**权限。经授权修正后，注销并重新登录，再生成一份报告。确认 GPO 已应用且提供了预期设置。本示例说明报告中应出现的结果。

排查用户策略时，还要确认用于获取 GPO 的 [受影响的计算机账户具有读取权限](https://learn.microsoft.com/en-us/troubleshoot/windows-server/group-policy/cannot-apply-user-gpo-when-computer-objects-dont-have-read-permissions)。

## 如果 GPResult 未说明失败原因

在受影响的计算机上，通过事件查看器打开组策略的**操作**日志。根据最近一次失败的处理实例的 **ActivityID** 找到对应事件。按照 [Microsoft 的组策略故障排除步骤](https://learn.microsoft.com/en-us/troubleshoot/windows-server/group-policy/applying-group-policy-troubleshooting-guidance)追踪这些事件。请将报告保留在组织内部。报告可能包含账户名、设备名和策略设置。

如果报告指向了错误的账户或链接，在更改作用域前请先了解 [Windows GPO 如何面向用户和计算机生效](/articles/what-are-gpos-group-policy-objects/)。
