---
title: "GPResult: Diagnose a Missing Windows Group Policy"
date: 2026-12-29
lastmod: 2026-12-29
toc: true
draft: false
description: "Use GPResult to find missing or denied Windows Group Policy objects and identify the GPO behind an effective setting."
genre: ["Windows Administration", "Active Directory"]
tags: ["GPResult", "Group Policy", "Troubleshooting"]
cover: "/img/cover/A_symbolic_art-style_image_illustrating_a_network_of_interc.webp"
coverAlt: "Interconnected gears on a dark background."
coverCaption: ""
---

Why did a Windows setting fail to reach the intended user or computer? **GPResult** reports the **Resultant Set of Policy (RSoP)** for a specific account or device. Use its HTML report to tell whether a Group Policy Object (GPO) is missing, denied, or applied with a different policy winning the setting.

- **Where to run it.** Use Command Prompt on the affected Windows 11 or Windows Server device joined to an Active Directory domain.
- **What you need.** Know the expected GPO and setting. Use the affected user’s session for user policy and an elevated prompt for computer policy.
- **Time and difficulty.** About 5–10 minutes to collect and read the first report. Reading the report requires no change to domain policy.

## Generate the report on the affected computer

In the affected user’s session, run the first command for user policy. For computer policy, run the second command from an elevated Command Prompt on the same device.

```bat
gpresult /scope user /h "%TEMP%\gp-user.html"
gpresult /scope computer /h "%TEMP%\gp-computer.html"
```

Open the file from the temporary folder of the account that ran the command. If the file already exists, choose a new filename to preserve the earlier report. Confirm the reported user or computer and processing time before comparing results. For a text summary, use `gpresult /scope user /r` or `gpresult /scope computer /r` in the same scope. The [GPResult command reference](https://learn.microsoft.com/en-us/windows-server/administration/windows-commands/gpresult) lists the report options and platform-specific details.

On Windows ARM64, use `"%SystemRoot%\SysWOW64\gpresult.exe"` in place of `gpresult` with the same arguments. If [Windows Server Core](https://learn.microsoft.com/en-us/troubleshoot/windows-server/group-policy/agpm-gpresult-not-working) rejects `/h`, use the `/r` summary and the event log checks below.

## Read the result and choose a check

| Report shows | What to check next |
| --- | --- |
| The GPO appears under denied or filtered policies | Read the reason. Check the security filter, WMI filter, or whether the relevant GPO section is disabled. |
| The GPO appears in neither list | Confirm the account’s OU, enabled links, inheritance, and Group Policy processing events. |
| The GPO applied, but the setting differs | Find the setting in the report and check which GPO supplied it. Compare precedence in the Group Policy Management Console (GPMC). |

**Example.** Ana signs in to `PC-01` and expects `Pilot-User` to remove Run from the Start menu. Her user report shows `Pilot-User` denied by security filtering. Check the intended pilot group membership and the GPO’s **Read** and **Apply Group Policy** permissions in GPMC. After an authorized correction, sign out, sign in again, and generate a fresh report. Confirm the GPO is applied and supplies the expected setting. This example illustrates the expected report findings.

For user policy, also check that the [affected computer account has Read permission](https://learn.microsoft.com/en-us/troubleshoot/windows-server/group-policy/cannot-apply-user-gpo-when-computer-objects-dont-have-read-permissions) to retrieve the GPO.

## If GPResult does not explain the failure

On the affected computer, open the Group Policy **Operational** log in Event Viewer. Match events to the latest failing processing instance using its **ActivityID**. Follow [Microsoft’s Group Policy troubleshooting walkthrough](https://learn.microsoft.com/en-us/troubleshoot/windows-server/group-policy/applying-group-policy-troubleshooting-guidance) to trace those events. Keep reports within your organization. They can contain account names, device names, and policy settings.

If the report points to the wrong account or link, review [how Windows GPOs target users and computers](/articles/what-are-gpos-group-policy-objects/) before changing the scope.
