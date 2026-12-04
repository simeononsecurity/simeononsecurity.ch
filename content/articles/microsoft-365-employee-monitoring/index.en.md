---
title: "What Your Employer Sees in Microsoft 365: Teams, Files, and Copilot"
date: 2026-12-03
lastmod: 2026-12-03
toc: true
draft: false
description: "Find out who sees Teams attendance, work files, deleted chats, and Copilot prompts in Microsoft 365, and what changes on a managed device."
genre: ["Privacy", "Cybersecurity"]
tags: ["Microsoft 365", "employee monitoring", "Microsoft Teams", "Microsoft Purview", "Viva Insights", "Microsoft Copilot"]
cover: "/img/cover/microsoft-365-employee-monitoring.webp"
coverAlt: "Editorial illustration of a laptop displaying separate activity, meeting, and document panels"
coverCaption: ""
---

Your employer has several ways to see **activity and content in your Microsoft 365 work account**. A Teams organizer might see when you joined a meeting. Someone with an assigned reporting role might see your message counts, and a compliance investigator with the right permissions might retrieve messages preserved under a retention policy. Each view serves a different purpose and depends on **who has access, which settings apply, and what data still exists**. [Microsoft 365 usage reports](https://learn.microsoft.com/en-us/microsoft-365/admin/activity-reports/activity-reports) · [Teams attendance policy](https://learn.microsoft.com/en-us/microsoftteams/teams-analytics-and-reports/meeting-attendance-report) · [Microsoft Purview eDiscovery](https://learn.microsoft.com/en-us/purview/edisc)

## Who sees what in Microsoft 365?

Start with **the person’s role and the question they’re trying to answer**. A manager who organized a meeting has access through the organizer role. The same manager needs separate permissions to view named usage reports or search retained content.

| Microsoft 365 feature | Who typically has access | What the feature shows |
|---|---|---|
| **Adoption Score** | Eligible admin and reader roles | Organization-level adoption and optional group aggregates |
| **Usage reports** | Assigned reporting and eligible admin roles | Activity counts and last activity dates, with names concealed by default |
| **Teams attendance** | Meeting organizer and eligible co-organizers | Attendance and timing where policy permits both |
| **Viva Insights** | Enabled managers and leaders | Aggregated collaboration patterns, subject to privacy thresholds |
| **Purview Audit** | Authorized audit users | Records of supported events |
| **Purview eDiscovery** | Authorized investigators | Searchable content within the investigation’s scope |

*For a specific incident, ask which feature produced the record before drawing a conclusion from a count, timestamp, or search result.*

## How to read Teams activity and attendance

### Adoption Score and named usage reports

**Adoption Score** summarizes how an organization uses Microsoft 365. Microsoft also supports optional group-level reporting, such as by department or region. The **Teams User Activity report** is a separate usage report with user-level counts for private chat messages, channel posts and replies, calls, and meetings. [Adoption Score overview](https://learn.microsoft.com/en-us/microsoft-365/admin/adoption/adoption-score) · [Adoption Score privacy controls](https://learn.microsoft.com/en-us/microsoft-365/admin/adoption/privacy) · [Teams User Activity report](https://learn.microsoft.com/en-us/microsoft-365/admin/activity-reports/microsoft-teams-user-activity-preview)

Microsoft conceals **user, group, and site identifiers** in usage reports by default. A Global Administrator has a setting to reveal them. The **Usage Summary Reports Reader** role still receives summaries without user details. Microsoft says reports typically become available within 24 to 72 hours. [Usage report roles and privacy settings](https://learn.microsoft.com/en-us/microsoft-365/admin/activity-reports/activity-reports)

Take care with **audio duration** in the Teams report. Microsoft defines the field as participation time in calls or meetings where the user sent or received audio. A 45-minute entry tells you little about how long someone spoke. [Teams metric definitions](https://learn.microsoft.com/en-us/microsoft-365/admin/activity-reports/microsoft-teams-user-activity-preview)

### Meeting attendance and call quality

**Attendance reports** come from individual meetings. A Teams admin sets whether reports are off, always on, or up to the organizer. When a report is available, the organizer and eligible co-organizers have access. [Meeting attendance policy](https://learn.microsoft.com/en-us/microsoftteams/teams-analytics-and-reports/meeting-attendance-report) · [Organizer and co-organizer access](https://support.microsoft.com/en-us/teams/meetings/manage-meeting-attendance-reports-in-microsoft-teams)

Two separate policy settings control **attendee inclusion** and **attendee details**. Attendees use **Identify me in attendance reports** to choose whether to appear when their policy gives them a choice. The details setting controls whether the report includes join time, leave time, and duration or only who attended. [Attendance policy options](https://learn.microsoft.com/en-us/microsoftteams/teams-analytics-and-reports/meeting-attendance-report)

For a choppy call, support teams have **Call Quality Dashboard** to investigate wider quality trends and **Call Analytics** to diagnose individual calls or meetings. Access varies by Teams role. These tools help investigate a bad connection, while the attendance report answers who joined the meeting. [Call Quality Dashboard setup and roles](https://learn.microsoft.com/en-us/microsoftteams/turning-on-and-using-call-quality-dashboard) · [Teams Call Analytics](https://learn.microsoft.com/en-us/microsoftteams/use-call-analytics-to-troubleshoot-poor-call-quality)

**Example:** In a fictional project meeting, a report shows an attendee joined at 10:04 and left at 10:26. The row records **22 minutes of connection time** for the session shown. To confirm who accepted the follow-up work, check the meeting notes or task record. The attendance report answers a different question.

### What Viva Insights shows a manager

**Viva Insights** shows enabled managers and leaders aggregated collaboration patterns, such as time spent in meetings. Microsoft distinguishes **minimum team size**, which helps determine manager eligibility, from **minimum group size**, which suppresses results for groups below the threshold in applicable views. Microsoft documents five as the minimum for those settings and allows higher thresholds. Manager access also depends on configuration. [Viva Insights manager settings](https://learn.microsoft.com/en-us/viva/insights/advanced/setup-maint/manager-settings) · [Viva Insights privacy protections](https://learn.microsoft.com/en-us/viva/insights/advanced/privacy/privacy)

**Example:** If the organization sets the minimum group size to eight and only six people in a group are active in Outlook and Teams for a week, Viva suppresses the organization insight for views using the threshold. An aggregate for a larger active group might support a conversation about recurring meetings. Use **work outcomes and conversations with staff** to evaluate individual contributions.

## What happens to files and deleted messages?

### Audit records and searchable content

**Microsoft Purview Audit** records supported actions. For example, an investigator with audit permissions might look for a SharePoint download and check the recorded operation, user, timestamp, and item. **eDiscovery** searches content, such as messages or documents, in supported locations. Access depends on assigned permissions and case scope. [Audit activities](https://learn.microsoft.com/en-us/purview/audit-log-activities#file-and-page-activities) · [Audit record properties](https://learn.microsoft.com/en-us/purview/audit-log-detailed-properties) · [eDiscovery permissions](https://learn.microsoft.com/en-us/purview/edisc-permissions)

The **Audit (Standard)** default is 180 days. With **Audit (Premium)**, eligible users’ Exchange Online, SharePoint, OneDrive, and Microsoft Entra audit records have a one-year default. Other activities generally default to 180 days. Custom audit retention policies take precedence where applicable. [Purview audit retention policies](https://learn.microsoft.com/en-us/purview/audit-log-retention-policies)

These periods govern **event records**. Retention for the underlying document or chat follows its own rules.

{{< figure src="purview-audit-retention-comparison.webp" alt="Bar chart comparing the 180-day Audit Standard default with the one-year Premium default for eligible workloads" caption="Workload, user licensing, and custom policies determine which audit retention period applies" >}}

### SharePoint versions and a former employee’s OneDrive

**Version history** stores earlier versions of a file under SharePoint and OneDrive version limits. This helps answer, “What did the file say before this change?” The **audit log** helps answer, “Which account performed a supported action on this file?” Access to the file itself follows sharing permissions and administrative procedures. [SharePoint and OneDrive version history limits](https://learn.microsoft.com/en-us/sharepoint/document-library-version-history-limits)

For an employee who leaves, **OneDrive delegation** might give the manager access after account deletion. Microsoft documents automatic delegation to the listed manager by default when configured, with a secondary owner option. The default OneDrive retention period after account deletion is 30 days and is configurable. [OneDrive retention and deletion](https://learn.microsoft.com/en-us/sharepoint/retention-and-deletion)

### Deleted Teams chats

Deleting a message removes the visible copy from Teams. A **retention policy or eDiscovery hold** might preserve a compliance copy, which authorized investigators might still find. How long the copy remains depends on the applicable policy or hold. A file shared in Teams has its own lifecycle in SharePoint or OneDrive. [Retention for Teams](https://learn.microsoft.com/en-us/purview/retention-policies-teams) · [Finding Teams content in eDiscovery](https://learn.microsoft.com/en-us/purview/edisc-search-teams)

{{< figure src="teams-message-deletion-and-hold.webp" alt="Diagram showing a deleted Teams message leaving the chat view while a hold preserves a searchable compliance copy" >}}

## Who sees Microsoft 365 Copilot prompts?

**Microsoft 365 Copilot** honors the signed-in user’s access to organizational content. For example, if a SharePoint policy draft is already shared with everyone in the organization, Copilot might surface the draft to someone with access. Review **who has permission to open the file** when investigating an unexpected result. [Microsoft Copilot data privacy and access permissions](https://learn.microsoft.com/en-us/copilot/microsoft-365/microsoft-365-copilot-privacy)

**Copilot interaction records** follow separate rules. Audit records describe activity and accessed resources. Microsoft documents prompt and response text as stored in a hidden folder in the user’s Exchange mailbox, where authorized investigators search for eligible content through eDiscovery. **Retention policies** govern preservation and deletion for covered interactions. [Copilot auditing architecture](https://learn.microsoft.com/en-us/copilot/plan/architecture-data-protection-auditing) · [Copilot data in eDiscovery](https://learn.microsoft.com/en-us/purview/edisc-search-copilot-data) · [Copilot retention policies](https://learn.microsoft.com/en-us/purview/retention-policies-copilot)

## Does a personal laptop change what your employer sees?

Using a personal device still creates **work-account activity** when you sign in and use Teams, OneDrive, or other work services. Microsoft Entra sign-in logs cover authentication, including the user, application, and status of the sign-in. [Microsoft Entra sign-in logs](https://learn.microsoft.com/en-us/entra/identity/monitoring-health/concept-sign-ins)

**Intune enrollment** exposes device identifiers such as the model and serial number to authorized staff. Microsoft lists personal browsing history outside the information exposed by enrollment. This describes enrollment visibility alone. For more on workplace policies for personal devices, see the [bring-your-own-device policy guide](/articles/the-challenges-and-opportunities-of-implementing-a-byod-policy/). [Intune enrollment visibility](https://learn.microsoft.com/en-us/intune/intune-service/user-help/what-info-can-your-company-see-when-you-enroll-your-device-in-intune)

On an endpoint covered by **Microsoft Defender for Endpoint**, security analysts with the necessary permissions might see network connection events. The documented `DeviceNetworkEvents` table includes a remote URL or domain field. A recorded connection might come from an application or background process, so check the initiating process before interpreting the connection as a person’s browsing activity. [Defender network event fields](https://learn.microsoft.com/en-us/defender-xdr/advanced-hunting-devicenetworkevents-table) · [Defender advanced hunting access](https://learn.microsoft.com/en-us/defender-xdr/advanced-hunting-overview)

{{< youtube id="JAN-NApZlCA" title="Microsoft Teams Is Watching You | Here's What They See" enable="true" >}}

## What to ask IT or HR

1. **Find your workplace privacy notice.** Ask which Microsoft 365 services and device tools collect data, what the organization uses the data for, and who sees named records.
2. **Ask about the specific action.** For a Teams meeting, check the attendance policy and organizer access. For a deleted chat or Copilot interaction, ask about retention and holds.
3. **Check device enrollment separately.** If enrolled in Intune, use **Company Portal → Device Details** to check how the organization classifies the device. Ask IT which security tools or work profiles apply as well.
4. **For managers, start with the decision.** Use the least detailed view suited to the problem. For example, check whether recurring meetings take up more team time than expected before requesting named attendance records.

For UK workplaces, the **Information Commissioner’s Office** discusses lawful basis, transparency, necessity, and proportionality in its worker-monitoring guidance. Microsoft also provides **Office 365 data protection impact assessment guidance** for organizations evaluating how they deploy and use the service. Start with the rules and notices for your own workplace. [ICO worker-monitoring guidance](https://ico.org.uk/for-organisations/uk-gdpr-guidance-and-resources/employment/monitoring-workers/data-protection-and-monitoring-workers/) · [Microsoft guidance for Office 365 data controllers](https://learn.microsoft.com/en-us/compliance/regulatory/gdpr-dpia-office365)

**Ask for the name of the report or policy** whenever someone says Microsoft 365 tracks an activity. The answer tells you which roles have access, what the record measures, and whether the organization still holds the underlying content.

## References

- [Microsoft 365 reports and identifier privacy settings](https://learn.microsoft.com/en-us/microsoft-365/admin/activity-reports/activity-reports)
- [Microsoft Teams attendance and engagement policy](https://learn.microsoft.com/en-us/microsoftteams/teams-analytics-and-reports/meeting-attendance-report)
- [Microsoft Viva Insights privacy protections](https://learn.microsoft.com/en-us/viva/insights/advanced/privacy/privacy)
- [Microsoft Purview Audit](https://learn.microsoft.com/en-us/purview/audit-solutions-overview) and [Microsoft Purview eDiscovery](https://learn.microsoft.com/en-us/purview/edisc)
- [Microsoft Copilot data, privacy, and security](https://learn.microsoft.com/en-us/copilot/microsoft-365/microsoft-365-copilot-privacy)
- [Data protection and monitoring workers, UK Information Commissioner’s Office](https://ico.org.uk/for-organisations/uk-gdpr-guidance-and-resources/employment/monitoring-workers/data-protection-and-monitoring-workers/)
- [Microsoft Teams Is Watching You | Here's What They See, The Future Workplace](https://www.youtube.com/watch?v=JAN-NApZlCA)
