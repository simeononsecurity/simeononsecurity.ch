---
title: "Automating Windows Server STIG Compliance with STIG Scripts"
date: 2020-09-09
lastmod: 2026-12-23
toc: true
draft: false
description: "Historical Windows Server STIG automation for 2012 R2, 2016 and 2019, with guidance for evaluating current baselines."
genre: ["Windows Server", "STIG Compliance", "Automation", "Scripting", "Enterprise Environments", "Security", "Windows Server 2012", "Windows Server 2012 R2", "Windows Server 2016", "Windows Server 2019"]
tags: ["Automation", "Windows STIG", "Windows Server 2012", "Windows Server 2012 R2", "Windows Server 2016", "Windows Server 2019", "PowerShell", "Script", "STIGing", "Compliance", "Enterprise Environments", "Hardware Requirements", "Telemetry Blocking", "Macros", "Bloatware", "Physical Attacks", "Standalone Systems", "System Documentation", "Bitlocker", "Rebooting", "Windows Server", "STIG Compliance", "Automation", "Scripting", "Security", "Windows Server 2012", "Windows Server 2012 R2", "Windows Server 2016", "Windows Server 2019"]
cover: "/img/cover/stiging-standalone-windows-servers.webp"
coverAlt: "An illustration of a modern server room with a glowing server rack and interconnected digital nodes in the background, all set against a dark navy backdrop."
coverCaption: ""
---

## Historical scope

The [standalone Windows Server STIG script](https://github.com/simeononsecurity/Standalone-Windows-Server-STIG-Script) is a historical reference for automating security settings on older standalone servers. Its README lists these operating-system baselines:

- Windows Server 2012 R2: STIG V3R2
- Windows Server 2016: STIG V2R2
- Windows Server 2019: STIG V2R2

These are historical revisions, not current baselines or evidence of compatibility with Windows Server 2022 or 2025. Do not use the separate Windows 10/11 client automation on a server.

## Evaluate the current requirements

Security Technical Implementation Guides (STIGs) describe configuration requirements for specific products and versions. Automation reduces repetitive configuration work, but completing a script does not demonstrate compliance. Review the applicable settings for the server's roles, hardware, installed applications and security policy.

- Consult the [DoD STIG catalog](https://www.cyber.mil/stigs) for the applicable current requirements and revision.
- Check the OS edition and security-update status against the [Microsoft lifecycle policy](https://learn.microsoft.com/en-us/lifecycle/).
- Compare settings with the [Microsoft Security Compliance Toolkit](https://www.microsoft.com/en-us/download/details.aspx?id=55319). A Microsoft baseline is not a substitute for the applicable STIG.

## Before applying configuration changes

1. Review the server-specific source and every policy change. Do not execute a downloaded script directly.
2. Back up existing policies and data, and establish a recovery plan.
3. Test in an isolated environment matching the target server before any production deployment.
4. After approved deployment, verify service functionality and individual STIG checks. Record exceptions and manual checks separately.

The historical script is not a verified installation guide for modern Windows Server releases and does not guarantee compliance.
