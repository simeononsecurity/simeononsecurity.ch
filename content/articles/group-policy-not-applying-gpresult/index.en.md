---
title: "Group Policy Not Applying? Diagnose the Failure with GPResult"
date: 2026-12-29
lastmod: 2026-12-29
toc: true
draft: false
description: "Group Policy not applying? Use GPResult to find missing links, security denials, and settings overridden by another GPO."
genre: ["Windows Administration", "Systems Troubleshooting"]
tags: ["Group Policy", "GPResult", "Active Directory", "GPO Precedence"]
cover: "/img/cover/group-policy-gpresult-diagnostics.webp"
coverAlt: "Illustration of a magnifying glass over overlapping report sheets beside a workstation"
coverCaption: ""
---

You set a computer policy in Active Directory, but the workstation still uses the old setting. Why is Group Policy not applying? Run GPResult on the affected computer and check three things in order. **Is the GPO in scope? Did the computer pass security filtering? Which GPO won for the setting?**

You will leave this lab with six HTML reports and a diagnostic record linking each change to its result. For a refresher on links and inheritance, read the [Group Policy Objects explainer](/articles/what-are-gpos-group-policy-objects/).

<!--more-->

## Prepare one test OU and capture reports

Use a nonproduction Active Directory domain, one organizational unit named `GPResult-Lab`, and one domain-joined Windows 11 Pro or Enterprise x64 workstation named `LAB-PC01`. Put the **computer account** directly in the test OU. Use an account authorized to manage the lab GPOs and their links, plus local administrator access on the client.

In Group Policy Management Console (GPMC), create two unlinked GPOs named `LAB-GP-Target` and `LAB-GP-Override`. In each, edit **Computer Configuration > Policies > Administrative Templates > System > Display highly detailed status messages**. Set the target to **Enabled** and the override to **Disabled**. Leave computer configuration enabled in both, keep the default security filtering, and add no WMI filter. Check Group Policy Inheritance on the test OU for competing GPOs before starting. Microsoft documents the [detailed status messages setting](https://learn.microsoft.com/en-us/windows/client-management/mdm/policy-csp-admx-logon#verbosestatus).

Run the following on `LAB-PC01` in an elevated **Command Prompt**. Use a fresh local folder for each run. Wait for successful computer policy processing before saving a report. Run these commands one line at a time. Stop if folder setup or policy refresh fails.

```cmd
set "GPRESULT_RUN=%USERPROFILE%\GPResult-Lab-%RANDOM%-%RANDOM%"
mkdir "%GPRESULT_RUN%" && cd /d "%GPRESULT_RUN%"
gpupdate /target:computer /force
gpresult /scope computer /h 01-scope-before.html
```

Open the HTML and verify the computer name, last policy processing time, and domain controller. Search the computer results for the GPO name, then search for the policy setting and its **Winning GPO**. GPResult reads the last processed Resultant Set of Policy (RSoP). GPUpdate requests a fresh processing cycle. See Microsoft's [GPResult](https://learn.microsoft.com/en-us/windows-server/administration/windows-commands/gpresult) and [GPUpdate](https://learn.microsoft.com/en-us/windows-server/administration/windows-commands/gpupdate) command references.

## Compare three before-and-after report pairs

These are **illustrative report excerpts** showing expected results. Generate your own HTML on Windows and use the exact messages from your reports in the diagnostic record.

### 1. The GPO is out of scope

With neither GPO linked, `01-scope-before.html` should omit `LAB-GP-Target` from both the applied and denied lists. In GPMC, confirm there is no link for the target on `GPResult-Lab` or any applicable parent or site. Link the target to the test OU. Keep the override unlinked.

```cmd
gpupdate /target:computer /force
gpresult /scope computer /h 01-scope-after.html
```

| Report | Expected excerpt |
|--------|------------------|
| **Before** | `LAB-GP-Target` absent |
| **After** | `LAB-GP-Target` applied. Target wins with **Enabled**. |

### 2. Security filtering denies the GPO

Keep the target linked. In its **Delegation > Advanced** permissions, leave **Read** allowed for **Authenticated Users** and clear **Allow** for **Apply Group Policy**. Leave the Deny box clear and verify there is no other Apply grant for the lab computer. Refresh and save the before report.

```cmd
gpupdate /target:computer /force
gpresult /scope computer /h 02-security-before.html
```

In the target GPO's **Scope > Security Filtering**, add `LAB-PC01` as a computer object. Verify the computer now has **Read** and **Apply Group Policy**. Refresh and save the after report. If the computer does not appear, select **Object Types > Computers** in the object picker.

```cmd
gpupdate /target:computer /force
gpresult /scope computer /h 02-security-after.html
```

| Report | Expected excerpt |
|--------|------------------|
| **Before** | `LAB-GP-Target` listed as denied for security filtering |
| **After** | `LAB-GP-Target` applied. Target wins with **Enabled**. |

### 3. Another GPO wins for the setting

Keep the target's working permissions. Link `LAB-GP-Override` to the same OU and put it at **link order 1**. Within one OU, the lowest link order number normally has precedence. See Microsoft's [Group Policy processing rules](https://learn.microsoft.com/en-us/windows-server/identity/ad-ds/manage/group-policy/group-policy-processing).

```cmd
gpupdate /target:computer /force
gpresult /scope computer /h 03-precedence-before.html
```

On the OU's **Linked Group Policy Objects** tab, move `LAB-GP-Target` to link order 1. Leave both links enabled. Refresh and save the after report.

```cmd
gpupdate /target:computer /force
gpresult /scope computer /h 03-precedence-after.html
```

| Report | Expected excerpt |
|--------|------------------|
| **Before** | Both GPOs applied. Override wins with **Disabled**. |
| **After** | Both GPOs applied. Target wins with **Enabled**. |

## Save the diagnostic record and restore the lab

Use this completed example as a template. Attach each report pair to your ticket or approved evidence store. Include the **processing time and domain controller from each report**. Restrict access to the HTML because it identifies computers, accounts, groups, and policy settings.

| Record field | Lab example |
|--------------|-------------|
| **Target** | `LAB-PC01`, computer scope, `GPResult-Lab` OU |
| **Expected setting** | Display highly detailed status messages, **Enabled** |
| **Scope** | `01-scope-before.html` / `01-scope-after.html`. Added the OU link. Target became visible and applied. |
| **Security** | `02-security-before.html` / `02-security-after.html`. Granted Read and Apply to the test computer. The denial cleared. |
| **Precedence** | `03-precedence-before.html` / `03-precedence-after.html`. Moved the target to link order 1. Winner changed from override to target. |

Copy these fields into your ticket for each HTML file.

```text
Report file:
Capture time and time zone:
Last computer policy processing time:
Domain controller:
GPO status or denial reason:
Winning GPO and setting value:
```

If the report stays stale or refresh fails, use **Event Viewer > Applications and Services Logs > Microsoft > Windows > GroupPolicy > Operational**. Match the failed cycle by its **ActivityID**, then check the recorded error and which domain controller processed the policy. After an edit, verify the client is seeing the new GPO and link state through domain replication before changing anything else. For a user-side issue, collect the affected user's results with `gpresult /scope user /h user.html` in their session. Microsoft's [Group Policy troubleshooting guidance](https://learn.microsoft.com/en-us/troubleshoot/windows-server/group-policy/applying-group-policy-troubleshooting-guidance) walks through the event correlation.

When you finish, remove only the two lab links, refresh computer policy, and capture a cleanup report. Verify both lab GPOs are absent and compare the setting with the original baseline. Keep the before-and-after pair for each decision so the next administrator sees what changed and why.
