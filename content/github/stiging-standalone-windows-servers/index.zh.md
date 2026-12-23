---
title: "使用 STIG 脚本自动化 Windows Server STIG 合规性"
date: 2020-09-09
lastmod: 2026-12-23
description: "Windows Server 2012 R2、2016 和 2019 的历史 STIG 自动化参考，以及评估当前安全基线的方法。"
---

## 历史适用范围

[独立 Windows Server 的 STIG 脚本](https://github.com/simeononsecurity/Standalone-Windows-Server-STIG-Script) 是旧版独立服务器安全设置自动化的历史参考。其 README 列出了以下操作系统基线：

- Windows Server 2012 R2: STIG V3R2
- Windows Server 2016: STIG V2R2
- Windows Server 2019: STIG V2R2

这些是历史修订版本，不是当前基线，也不能证明与 Windows Server 2022 或 2025 兼容。请勿在服务器上使用单独的 Windows 10/11 客户端自动化工具。

## 评估当前要求

安全技术实施指南（STIG）规定特定产品及版本的配置要求。自动化可减少重复配置工作，但脚本执行完成并不能证明合规。请审查适用于服务器角色、硬件、已安装应用程序和安全策略的设置。

- 查阅 [DoD 的 STIG 目录](https://www.cyber.mil/stigs)，确认当前适用的要求和修订版本。
- 根据 [Microsoft 生命周期策略](https://learn.microsoft.com/en-us/lifecycle/) 检查操作系统版本和安全更新状态。
- 使用 [Microsoft Security Compliance Toolkit](https://www.microsoft.com/en-us/download/details.aspx?id=55319) 比较设置。Microsoft 安全基线不能替代适用的 STIG。

## 应用配置更改之前

1. 审查服务器专用源代码和每项策略更改。不要直接执行下载的脚本。
2. 备份现有策略和数据，并制定恢复计划。
3. 在部署到生产环境之前，先在与目标服务器匹配的隔离环境中测试。
4. 经批准完成部署后，验证服务功能和每项 STIG 检查结果。单独记录例外及手动检查。

此历史脚本不是经过验证的现代 Windows Server 版本安装指南，也不保证合规。
