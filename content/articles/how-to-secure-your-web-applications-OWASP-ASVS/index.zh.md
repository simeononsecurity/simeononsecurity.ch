---
title: "使用 OWASP ASVS 保护 Web 应用程序"
date: 2023-04-03
lastmod: 2027-01-01
toc: true
draft: false
description: "使用 OWASP ASVS 整理 Web 应用程序的安全要求、测试和验证证据。"
tags: ["Web 应用程序安全", "OWASP", "ASVS", "应用程序安全", "安全标准", "网络安全", "漏洞管理", "安全编码", "渗透测试", "威胁建模", "安全控制", "安全评估", "自动化安全测试", "手动安全测试", "安全开发生命周期", "安全最佳实践", "数据安全", "风险管理", "合规", "信息安全"]
cover: "/img/cover/An_armored_shield_featuring_the_letters_ASVS_in_bold.webp"
coverAlt: "一面带有粗体 ASVS 字母的装甲盾牌，保护着后方的 Web 应用程序。"
coverCaption: ""
---

**如何使用 OWASP Application Security Verification Standard 保护 Web 应用程序**

______

## 引言

**OWASP Application Security Verification Standard (ASVS)** 是一套全面的 Web 应用程序安全框架。它列出最佳实践，并为开发人员和安全专业人员提供清晰的路线图，帮助他们构建和维护安全的 Web 应用程序。本文介绍如何实施 ASVS，以加强应用程序安全。

______

## 了解 OWASP ASVS

OWASP ASVS 是由社区推动的项目，负责制定 Web 应用安全标准。该标准设有**三个验证级别**。按应用的风险选择级别，并明确评估采用的版本。[OWASP ASVS 5.0.0 版](https://owasp.org/www-project-application-security-verification-standard/)于 2025 年 5 月 30 日发布。

______

## 三个验证级别 {#四个验证级别}

### 级别 1：机会型

此级别为低风险应用提供基础安全保障。使用**自动化安全测试**查找常见漏洞，并验证扫描工具无法评估的适用要求。

### 级别 2：标准

第 2 级涵盖广泛的应用安全基线要求。当某项要求需要审查代码、设计或配置时，请用**手动安全测试**补充自动化测试。

### 级别 3：高级

第 3 级为安全需求更高的应用增加了**高保障要求**。按各项要求选择合适的证据，例如代码审查、经授权的渗透测试或威胁建模。

### 高风险系统的验证证据 {#级别-4最高}

如果应用处理高度敏感的数据或支持关键基础设施，请记录适用的**第 3 级要求**如何通过验证。单独记录风险评估提出的额外检查。为每项结果注明版本和要求编号，例如 **`v5.0.0-1.2.5`**，以便审核人员查阅正确的版本。

______

## 在 Web 应用程序中实施 OWASP ASVS

### 步骤 1：确定应用程序的风险概况

识别与应用程序相关的**威胁和风险**，以确定合适的 ASVS 验证级别。考虑应用程序处理的数据类型、安全漏洞可能造成的影响，以及适用的法规要求。

### 步骤 2：查看 ASVS 要求

熟悉所选验证级别对应的 ASVS 要求。[ASVS 的 GitHub 仓库](https://github.com/OWASP/ASVS)提供每项要求及相关安全控制的详细信息。

### 步骤 3：将安全融入开发流程

在设计、编码、测试和部署等整个开发周期中采用安全最佳实践。使用 [OWASP ZAP](https://www.zaproxy.org/) 执行自动化安全测试，并使用 [OWASP Dependency-Check](https://owasp.org/www-project-dependency-check/) 检查第三方库中的漏洞。

### 步骤 4：开展安全评估

通过代码审查和渗透测试等手动安全评估，验证应用程序的安全控制。与安全专业人员合作，或聘请外部安全公司进行全面评估。

#### 步骤 5：维护并改进安全性

持续监控和更新应用程序的安全状况。定期审查并更新安全控制，以应对新的威胁和漏洞。

______

## 结论

OWASP ASVS 为保护 Web 应用程序提供了可靠框架。实施 ASVS 有助于在开发周期早期识别并修复漏洞，并在应用程序的整个生命周期中维持安全。按照本文的步骤加强 Web 应用程序安全，并保护用户数据。

### 参考资料

- [OWASP ASVS GitHub](https://github.com/OWASP/ASVS)
- [OWASP ZAP](https://www.zaproxy.org/)
- [OWASP Dependency-Check](https://owasp.org/www-project-dependency-check/)
- [NIST Special Publication 800-53](https://nvlpubs.nist.gov/nistpubs/SpecialPublications/NIST.SP.800-53r5.pdf)
